from django.conf import settings
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.middleware.csrf import get_token
from django.contrib.auth import get_user_model, login, logout, authenticate
from django.forms.models import model_to_dict

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

from authentication.validations.password import validate_changing_password

from app_utils.helpers import get_visitor_ip_address
from app_utils.error import CustomError, CustomErrorAsDict
from app_utils.send_email_partner import send_email_corp
from authentication.utils import ALLOW_SSA_EMAIL_DOMAINS, check_active_user
from otp.utils import is_otp_on_cooldown, is_otp_too_many
from account.utils import get_system_roles, is_identified_as_ssa_account

from account.models import display_role, login_tx, user_display_role
from otp.models import OtpToken

from account.serializers import AccountSerializer

import logging

User = get_user_model()
logging = logging.getLogger(__name__)


# Custom error
class DuplicateError(Exception):
    pass


class InvalidTokenError(Exception):
    pass


class TokenRequestNotFoundError(Exception):
    pass


class RequestOnCooldownError(Exception):
    pass


class TooManyRequestError(Exception):
    pass


class WrongCredential(Exception):
    pass


class CSRFToken(APIView):
    """Get CSRF token"""

    def get(self, request):
        return JsonResponse({"token": get_token(request)})


class LoginWithOtp(APIView):

    @method_decorator(csrf_protect)
    def post(self, request):

        try:
            destination = request.data.get("destination")
            otp = request.data.get("otp_token")
            ref_code = request.data.get("ref_code")

            # Get account_user object based on destination (Email)
            account_user_obj = get_object_or_404(User, email=destination)
            channel = "email"

            otp_token_obj = OtpToken.objects.filter(
                channel=channel,
                dest=destination,
                type=f"login-{channel}",
                ref_code=ref_code,
            ).last()
            if otp_token_obj and otp_token_obj.verify_otp_token(otp):

                # Check if user had password before login
                # ! Except for Super Super Admin
                is_ssa = is_identified_as_ssa_account(account_user_obj)
                had_password = account_user_obj.has_usable_password() if not is_ssa else False

                # Reset the stored password
                # * Due to the business requirement, The password will be reset to unusable after login with OTP
                # ! Except for Super Super Admin
                if not is_ssa:
                    account_user_obj.set_unusable_password()
                
                # Login
                login(
                    request,
                    account_user_obj,
                    backend="django.contrib.auth.backends.ModelBackend",
                )
                ip = get_visitor_ip_address(request)
                login_tx(account=account_user_obj, ip=ip).save()
                otp_token_obj.invalidate()

                # ! Update partner, reset affiliate and roles if login at the different partner for Super Super Admin
                if is_ssa and account_user_obj.partner.id != settings.PARTNER_ID:
                    # Reset partner and affiliate
                    account_user_obj.partner_id = settings.PARTNER_ID
                    account_user_obj.affiliate = None

                    # Remove all roles and replace with Super Super Admin role of a new partner
                    user_display_role.objects.filter(user=account_user_obj).delete()
                    ssa_role_obj = display_role.objects.get(role__name="Super Super Admin", partner=settings.PARTNER_ID)
                    user_display_role.objects.create(user=account_user_obj, display_role=ssa_role_obj)

                account_user_obj.save()

                # Get list of system roles
                system_roles = get_system_roles(AccountSerializer(account_user_obj).data)

                return JsonResponse({"had_password": had_password, "system_roles": system_roles}, status=status.HTTP_200_OK)
            
            else:
                return JsonResponse(
                    {
                        "error": "Invalid or expired OTP token. Please try again.",
                        "error_i18n": "invalidOtpToken",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

        except Exception as error:
            logging.error(error)
            return JsonResponse(
                {
                    "error": "An error occurred. Please try again later.",
                    "error_i18n": "error500",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class LoginRequestOtp(APIView):

    @method_decorator(csrf_protect)
    def post(self, request):

        # ! Get the identifier from the request data from Super Super Admin login
        identifier = request.data.get("identifier", None)

        # Get the destination from the request data
        destination = request.data.get("destination", identifier)

        try:
            type_login = "login-email"
            channel = "email"
            account_user_obj = User.objects.filter(email=destination, partner=settings.PARTNER_ID).first()

            # ! Get the account_user object based on the identifier (Email) if the identifier is not None (Super Super Admin login)
            if identifier:
                account_user_obj = get_object_or_404(User, email=identifier, is_superuser=True, is_staff=True, belong_admin_unit=True)

            if not account_user_obj:
                raise Http404("This email is not registered in the system.")

            # Check if user is active
            if not check_active_user(account_user_obj):
                raise CustomErrorAsDict(
                    {"error": "User is not active", "error_i18n": "userNotActive"}
                )

            if is_otp_too_many(request):
                raise TooManyRequestError("Too many request")

            if is_otp_on_cooldown(type_login, request):
                raise RequestOnCooldownError("Requesting too fast")

            otp = OtpToken(
                channel=channel,
                dest=destination,
                type=type_login,
                requestor_ip=get_visitor_ip_address(request),
            )
            otp.send_otp(2, [destination, account_user_obj, otp])
            otp.save()

            # Check if user has password
            # ! Except for Super Super Admin
            has_password = False if is_identified_as_ssa_account(account_user_obj) else account_user_obj.has_usable_password()

            response_body = {
                "ref_code": otp.ref_code,
                "has_password": has_password,
            }
            if settings.BYPASS_EXTERNAL_SERVICE:
                response_body["otp_token"] = otp.otp_token

            # * BYPASS-ABLE FOR DEVELOPMENT
            if not settings.BYPASS_EXTERNAL_SERVICE:
                send_email_corp(
                    mail_template_no        = 'G1-2',
                    recipient_email_list    = [model_to_dict(account_user_obj, fields=['id', 'first_name', 'last_name', 'email', 'partner'])],
                    pref_lang               = account_user_obj.partner.B1_email_notification_language,
                    sender_id               = request.user.id if request.user.id else "",
                    partner_name            = account_user_obj.partner.name_en if account_user_obj.partner.B1_email_notification_language == "english" else account_user_obj.partner.name_th,
                    partner_domain_slug     = account_user_obj.partner.domain_slug,
                    otp_token               = otp.otp_token,
                    otp_token_ref_code      = otp.ref_code,
                    otp_token_created_at    = otp.created_at.strftime("%d/%m/%Y %X")
                )

            logging.info(f"otp {channel} login request success, ref={otp.ref_code}")
            return JsonResponse(response_body)

        except (
            CustomError,
            Http404,
            RequestOnCooldownError,
            TooManyRequestError,
        ) as error:
            logging.info(f"otp mobile login request failed: {str(error)}")
            should_disable_form = False

            if type(error) == Http404:
                response_status = status.HTTP_404_NOT_FOUND
                error = "This email is not registered in the system."
                error_i18n = "emailNotFound"
            elif type(error) == RequestOnCooldownError:
                response_status = status.HTTP_429_TOO_MANY_REQUESTS
                error = "The OTP has been sent. Please try again in 30 seconds."
                error_i18n = "otpOnCooldown"
            elif type(error) == TooManyRequestError:
                response_status = status.HTTP_429_TOO_MANY_REQUESTS
                error = "You have attempted to send SMS requests more than the limit of 10 times per day. Please try again tomorrow. If you believe this is a system error, please contact customer service."
                error_i18n = "tooManyRequest"
                should_disable_form = True
            else:
                response_status = status.HTTP_400_BAD_REQUEST
                error = str(error)

            return JsonResponse(
                {
                    "error": error,
                    "error_i18n": error_i18n,
                    "disable_form": should_disable_form,
                },
                status=response_status,
            )

        except CustomErrorAsDict as error:
            logging.info(f"otp mobile login request failed: {str(error)}")
            return JsonResponse(
                {"error": error.error, "error_i18n": error.error_i18n},
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:
            logging.exception(error)
            return JsonResponse(
                {"error": "เกิดข้อผิดพลาด กรุณาลองใหม่ในภายหลัง", "error_i18n": "error500"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class LoginWithUsername(APIView):

    @method_decorator(csrf_protect)
    def post(self, request):

        identifier = request.data.get("identifier")
        password = request.data.get("password")

        try:
            
            # [VALIDATION] Check if identifier and password are not empty
            if not identifier or not password:
                raise CustomError("Invalid authentication data")
            
            # Get account_user object based on identifier (Email)
            account_user_obj = User.objects.filter(email=identifier, partner=settings.PARTNER_ID).first()

            # ! [VALIDATION] Check if user is Super Super Admin if user object is not found
            is_ssa = is_identified_as_ssa_account(account_user_obj) if account_user_obj else False
            if not account_user_obj:
                candidate_obj = get_object_or_404(User, email=identifier, is_superuser=True, is_staff=True, belong_admin_unit=True)
                is_ssa = user_display_role.objects.filter(user=candidate_obj, display_role__role__name="Super Super Admin").exists()
                if not is_ssa:
                    logging.info(f"{identifier} login failed: User is not Super Super Admin.")
                    raise CustomError("Invalid authentication data")
                else:
                    logging.info(f"{identifier} found as Super Super Admin. Continue login.")
                    account_user_obj = candidate_obj

            # [VALIDATION] Check if user is active
            if not check_active_user(account_user_obj):
                raise CustomErrorAsDict(
                    {"error": "User is not active", "error_i18n": "userNotActive"}
                )
            
            # ! [VALIDATION] Check if user email is from allow email domains
            identifier_email_domain = identifier.split("@")[1]
            if is_ssa and identifier_email_domain not in ALLOW_SSA_EMAIL_DOMAINS:
                raise CustomError("Invalid authentication data")

            # Authenticate user and get user object
            user = authenticate(
                request, username=account_user_obj.username, password=password
            )
            if not user:
                raise WrongCredential("Wrong credential")
            
            # ! Send a request to LoginRequestOTP for getting OTP if user is a Super Super Admin
            if is_ssa:
                otp_response = LoginRequestOtp().post(request)
                return otp_response

            # Login and log login_tx
            login(request, user)
            ip = get_visitor_ip_address(request)
            login_tx(account=user, ip=ip).save()

            # Get list of system roles
            system_roles = get_system_roles(AccountSerializer(account_user_obj).data)

            logging.info(f"{identifier} login success.")
            return JsonResponse({"system_roles": system_roles}, status=status.HTTP_200_OK)

        except (CustomError, Http404, WrongCredential) as error:
            logging.info(f"{identifier} login failed: {str(error)}")

            if type(error) == Http404:
                response_status = status.HTTP_404_NOT_FOUND
                response_message = "ชื่อบัญชีผู้ใช้หรือรหัสผ่านไม่ถูกต้อง"
                response_message_i18n = "wrongCredential"
            elif type(error) == WrongCredential:
                response_status = status.HTTP_404_NOT_FOUND
                response_message = "ชื่อบัญชีผู้ใช้หรือรหัสผ่านไม่ถูกต้อง"
                response_message_i18n = "wrongCredential"
            else:
                response_status = status.HTTP_400_BAD_REQUEST
                response_message = str(error)
                response_message_i18n = "error400"

            return JsonResponse(
                {"error": response_message, "error_i18n": response_message_i18n},
                status=response_status,
            )

        except CustomErrorAsDict as error:
            logging.info(f"{identifier} login failed: {str(error)}")
            return JsonResponse(
                {"error": error.error, "error_i18n": error.error_i18n},
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:
            logging.exception(error)
            return JsonResponse(
                {"error": "เกิดข้อผิดพลาด กรุณาลองใหม่ในภายหลัง", "error_i18n": "error500"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class Logout(APIView):

    @method_decorator(csrf_protect)
    def get(self, request):
        logout(request)
        return redirect("/login")


class Password(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def put(self, request):
        """
        Change password
        @param      current_password    str             old password
        @param      new_password        str             new password
        @param      confirm_password    str             confirm new password
        @return                         JsonResponse    response or error
        """

        try:
            current_password = request.data.get("current_password")
            new_password = request.data.get("new_password")
            confirm_new_password = request.data.get("confirm_new_password")

            user = request.user

            # Validate changing password
            validate_changing_password(
                user, current_password, new_password, confirm_new_password
            )

            # Change password
            user.set_password(new_password)
            user.save()

            # * BYPASS-ABLE FOR DEVELOPMENT
            notified_user = False
            if not settings.BYPASS_EXTERNAL_SERVICE:
                send_email_corp(
                    mail_template_no        = 'G1-3',
                    recipient_email_list    = [model_to_dict(user, fields=['id', 'first_name', 'last_name', 'email', 'partner'])],
                    pref_lang               = user.partner.B1_email_notification_language,
                    sender_id               = request.user.id if request.user.id else "",
                    updated_at              = user.updated_at.strftime("%d/%m/%Y %X")
                )
                notified_user = True

            logging.info(f"Password changed for {user.username}")
            return JsonResponse({"notified": notified_user}, status=status.HTTP_200_OK)

        except ValueError as error:
            logging.error(f"Password change failed: {str(error)}")
            return JsonResponse(
                {
                    "error": str(error),
                    "error_i18n": "invalidChangingPassword",
                    "info": str(error),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except CustomErrorAsDict as error:
            logging.error(f"Password change failed: {str(error)}")
            return JsonResponse(
                {"error": error.error, "error_i18n": error.error_i18n},
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:
            logging.exception(error)
            return JsonResponse(
                {
                    "error": "An error occurred. Please try again later.",
                    "error_i18n": "error500",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
