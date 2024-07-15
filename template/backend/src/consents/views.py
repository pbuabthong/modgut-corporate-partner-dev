from consents.serializers import ConsentSerializer, RegPartnerSerializer
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.http.response import FileResponse, HttpResponse
from django.conf import settings

from django.contrib.auth import get_user_model
from django.forms.models import model_to_dict

from django_redis import get_redis_connection

from user_account.serializers import UserInfoSerializer

from rest_framework.views import APIView
from rest_framework import status

from app_utils.encode import hash_route_to_view_pdf_consent
from app_utils.create_url_for_account import generate_url_consent_slug
from app_utils.send_email_partner import send_email_corp
from app_utils.send_sms_partner import send_sms_corp
from app_utils.error import CustomErrorAsDict, get_custom_error_dict
from app_utils.client_noti_utils import dynamic_consent_case, prepare_recipient
from consents.utils.encrypt import system_process_and_encrypt_pdf
from consents.utils.decrypt import decrypt_customer_info
from consents.utils.consent import (
    consent_adult_create_pdf,
    consent_minor_create_pdf,
    reg_partner_adult_create_pdf,
    reg_partner_minor_create_pdf,
    check_is_store_in_system,
)
from consents.utils.permission import update_unregistered_to_active
from authentication.utils import generate_token_from_uid
from user_account.utils import (
    check_contact_match_existing,
    check_contact_uniqueness,
    check_active_client,
)
from customer.utils import check_customer_clientship_status

from user_profile.models import account_setting, custom_user, address
from user_account.models import customer
from consents.models import consent
from affiliate.models import affiliate, affiliate_customer
from mykits.models import lab_test
from partner.models import partner
from customer.models import register_with_partner

from datetime import date, datetime
import json
import os, random, logging
import time

User = get_user_model()

logging = logging.getLogger(__name__)

PROJECT_DIR = settings.BASE_DIR
LIST_PROTECTED_PDF_PWD = settings.LIST_PROTECTED_PDF_PWD


class ConsentRequest(APIView):
    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Handle consent request from nurse and send a link to customer.
        @param cid: customer's id
        @param destination: customer's contact
        @param channel: consent type (email or mobile)
        """
        try:
            cid = request.data.get("cid")
            destination = request.data.get("destination")
            channel = request.data.get("channel")

            customer_obj = customer.objects.get(id=cid)

            # Validation must ensure the customer belongs to the same affiliate as the staff sending the request
            is_different_affiliate = not affiliate_customer.objects.filter(
                customer_id=cid, affiliate=request.user.affiliate
            ).exists()

            if is_different_affiliate:
                logging.info(
                    f"Customer (id:{cid}) does not belong to the same affiliate as the staff."
                )
                return JsonResponse(
                    {
                        "error": "Customer does not belong to the same affiliate as the staff.",
                        "key": "isDifferentAffiliate",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # check customer clientship status
            customer_is_partner_customer = check_customer_clientship_status(
                cid, request.user.partner
            )

            is_minor_customer = customer_obj.parent is not None
            parent_is_partner_customer = False

            if is_minor_customer:
                pid = customer_obj.parent.id
                parent_is_partner_customer = check_customer_clientship_status(
                    pid, request.user.partner
                )

            # [VALIDATION] Check if customer has active consent
            customer_has_active_consent = consent.objects.filter(
                user=customer_obj, status="active"
            ).exists()

            # [VALIDATION] Adult customer already give consent
            if (
                not is_minor_customer
                and customer_has_active_consent
                and customer_is_partner_customer
            ):
                logging.info(f"Customer (id:{cid}) already has active consent.")
                return JsonResponse(
                    {
                        "error": "Customer already has active consent.",
                        "error_i18n": "alreadyHasActiveConsent",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # [VALIDATION] Minor customer already give consent
            if (
                is_minor_customer
                and customer_has_active_consent
                and customer_is_partner_customer
                and parent_is_partner_customer
            ):
                logging.info(f"Customer (id:{cid}) already has active consent.")
                return JsonResponse(
                    {
                        "error": "Customer already has active consent.",
                        "error_i18n": "alreadyHasActiveConsent",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # [VALIDATION] Check uniqueness of the destination
            # - Allow existing contact if it's the same as the current customer
            # - Check if the customer already has contact (email/mobile no.)
            # - Convert `channel` to `consent_type`

            # Get the ID to check, if the customer has a parent, use the parent ID, otherwise use the customer ID
            cid_to_check = cid if not customer_obj.parent else customer_obj.parent_id

            if channel == "mobile":
                is_unique = check_contact_uniqueness(
                    destination, channel, except_id=cid_to_check
                )
                if not is_unique:
                    raise CustomErrorAsDict(
                        {
                            "error": "Mobile number already exists.",
                            "error_i18n": "mobileAlreadyExists",
                            "info": destination,
                        }
                    )
                matched_existing = check_contact_match_existing(
                    cid_to_check, destination, channel
                )
                if not matched_existing:
                    raise CustomErrorAsDict(
                        {
                            "error": "Mobile number does not match the existing contact.",
                            "error_i18n": "mobileNotMatchExisting",
                            "info": destination,
                        }
                    )
                consent_method = "partner_sms"
            elif channel == "email":
                is_unique = check_contact_uniqueness(
                    destination, channel, except_id=cid_to_check
                )
                if not is_unique:
                    raise CustomErrorAsDict(
                        {
                            "error": "Email already exists.",
                            "error_i18n": "emailAlreadyExists",
                            "info": destination,
                        }
                    )
                matched_existing = check_contact_match_existing(
                    cid_to_check, destination, channel
                )
                if not matched_existing:
                    raise CustomErrorAsDict(
                        {
                            "error": "Email does not match the existing contact.",
                            "error_i18n": "emailNotMatchExisting",
                            "info": destination,
                        }
                    )
                consent_method = "partner_email"

            # Create token for nurse
            token = generate_token_from_uid(request.user.id)

            # Generate url for customer
            url = generate_url_consent_slug(
                user=customer_obj,
                contact=destination,
                consent_method=consent_method,
                staff_id=request.user.id,
                ws_token=token,
            )

            # Send Email or SMS (G2-1 / G2-2)
            # * BYPASS-ABLE FOR DEVELOPMENT
            if not settings.BYPASS_EXTERNAL_SERVICE:
                # prepare recipient
                pref_lang, partner_name, affiliate_name, recipient = prepare_recipient(
                    requester=request, customer_obj=customer_obj
                )

                # dynamiconsent case
                dynamic_case = dynamic_consent_case(
                    customer_is_partner_customer=customer_is_partner_customer,
                    customer_has_active_consent=customer_has_active_consent,
                    is_minor_customer=is_minor_customer,
                    parent_is_partner_customer=parent_is_partner_customer,
                )

                try:
                    if channel == "email":
                        # Send email to customer using celery
                        send_email_corp(
                            mail_template_no="G2-2" if is_minor_customer else "G2-1",
                            recipient_email_list=[recipient],
                            pref_lang=pref_lang,
                            sender_id=request.user.id,
                            affiliate_name=affiliate_name,
                            partner_name=partner_name,
                            dynamic_url=f"{settings.CSRF_TRUSTED_ORIGINS[0]}/consent/give/{url}",
                            dynamic_partner_domain_slug=f"{settings.CSRF_TRUSTED_ORIGINS[0]}",
                            dynamic_partner_name=partner_name,
                            dynamic_case=dynamic_case,
                            destination=destination,
                        )

                    else:
                        # Send SMS to customer using celery
                        sms_recipient = dict(
                            id=customer_obj.custom_user.id,
                            partner=request.user.partner.id,
                            dynamic_case=dynamic_case,
                        )
                        send_sms_corp(
                            mail_template_no="G2-2" if is_minor_customer else "G2-1",
                            recipient=sms_recipient,
                            pref_lang=pref_lang,
                            sender_id=request.user.id,
                            affiliate_name=affiliate_name,
                            url=f"{settings.CSRF_TRUSTED_ORIGINS[0]}/consent/give/{url}",
                            destination=destination,
                        )

                except Exception as e:
                    logging.error(f"Can't connect to RabbitMQ. {str(e)}")

            response_body = {"token": token}
            if settings.BYPASS_EXTERNAL_SERVICE:
                response_body.update({"url": url})

            logging.info(
                f"Nurse {request.user} is requesting consent to customer (id:{cid}) on {channel} ({destination}). [{url}]"
            )
            return JsonResponse(response_body)

        except customer.DoesNotExist:
            logging.error(
                f"user({request.user}) failed to request consent to customer({cid}) because customer does not exist."
            )
            return JsonResponse(
                {
                    "error": "Customer does not exist.",
                    "error_i18n": "customerDoesNotExist",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except CustomErrorAsDict as e:
            logging.error(
                f"user({request.user}) failed to request consent to customer({cid}) because {e.error}"
            )
            return JsonResponse(
                get_custom_error_dict(e),
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:
            # logging.error(f"Error at consent request: {error}")
            logging.error(
                f"user({request.user}) failed to request consent to customer({cid}). Error occured, {error}."
            )
            return JsonResponse(
                {"error": "Internal server error.", "error_i18n": "error500"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class ConsentResponse(APIView):
    def get(self, request):
        try:
            # Get parameters from url
            uidb64 = request.query_params.get("uidb64")
            token = request.query_params.get("token")
            contact = request.query_params.get("contact")
            consent_method = request.query_params.get("consent_method")
            staff_id = request.query_params.get("staff_id")
            ws_token = request.query_params.get("ws_token")
            is_withdraw = request.query_params.get("is_withdraw")

            # Decrypt parameters
            [
                uid,
                contact_val,
                cs_method,
                sid,
                ws_token,
            ] = decrypt_customer_info(
                request,
                uidb64,
                token,
                contact,
                consent_method,
                staff_id,
                ws_token,
            )

            customer_obj = customer.objects.get(id=uid)
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            staff_obj = User.objects.get(id=sid)
            affiliate_obj = staff_obj.affiliate

            is_partner_customer = check_customer_clientship_status(uid, partner_obj)

            is_minor_customer = customer_obj.parent
            parent_is_partner_customer = False
            if is_minor_customer:
                parent_id = customer_obj.parent.id
                parent_is_partner_customer = check_customer_clientship_status(
                    parent_id, partner_obj
                )

            # Check if customer has active consent
            has_active_consent = consent.objects.filter(
                user_id=uid, status="active"
            ).exists()

            already_has_active_consent = (
                not is_withdraw and has_active_consent and is_partner_customer
            )

            if is_minor_customer:
                already_has_active_consent = (
                    already_has_active_consent and parent_is_partner_customer
                )

            if already_has_active_consent:
                logging.info(f"Customer (id:{uid}) already has active consent.")
                return JsonResponse(
                    {
                        "error": "Customer already has active consent.",
                        "error_i18n": "alreadyHasActiveConsent",
                        "key": "alreadyHaveActiveConsent",
                        "uid": uid,
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Get customer object
            customer_obj = customer.objects.get(id=uid)
            customer_data = UserInfoSerializer(
                customer_obj,
                context={"request": request, "affiliate_obj": affiliate_obj},
            ).data

            logging.info(f"Customer ({customer_obj.id}) was going to give consent.")
            return JsonResponse(
                {
                    "uid": uid,
                    "contact": contact_val,
                    "consent_method": cs_method,
                    "staff_id": sid,
                    "customer_info": customer_data,
                    "ws_token": ws_token,
                    "is_active": has_active_consent,
                    "is_partner_customer": is_partner_customer,
                    "parent_is_partner_customer": parent_is_partner_customer,
                },
                safe=False,
            )

        except customer.DoesNotExist:
            logging.error(f"Customer (id:{uid}) does not exist.")
            return JsonResponse(
                {
                    "error": "Customer does not exist.",
                    "error_i18n": "customerDoesNotExist",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as error:
            logging.error(f"Error occurred while decrypting consent data: {error}")
            return JsonResponse(
                {
                    "error": "Internal server error.",
                    "error_i18n": "error500",
                    "info": str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Handle customer response to consent and notify to nurse.
        @param staff_id: nurse's id
        @param customer_id: customer's id
        @param consent_type: consent type (email or mobile)
        @param consent_destination: customer's contact
        @param ws_token: websocket token
        """

        # Get parameters and objects
        try:
            staff_id = request.data.get("staff_id")  # Nurse ID
            customer_id = int(request.data.get("customer_id"))
            consent_method = request.data.get("consent_method")
            consent_destination = request.data.get("consent_destination")
            ws_token = request.data.get("ws_token")

            # Get customer object (account_user, custom_user)
            customer_obj = customer.objects.get(id=customer_id)
            custom_user_obj = custom_user.objects.get(user_id=customer_obj)

            staff_obj = User.objects.get(id=staff_id, partner_id=settings.PARTNER_ID)

            # declare consent_type
            is_minor_customer = customer_obj.parent is not None
            if is_minor_customer:
                consent_type = "minor"
            else:
                consent_type = "adult"

            # For minor consent, set the email/phone number to the parent account, otherwise set to the customer account
            contact_account_obj = (
                customer_obj.parent if customer_obj.parent else customer_obj
            )
            contact_account_setting_obj = account_setting.objects.get(
                account_user=contact_account_obj
            )
            custom_user_obj_parent = (
                custom_user.objects.get(user_id=customer_obj.parent_id)
                if customer_obj.parent
                else None
            )
            address_obj = address.objects.get(custom_user_id_id=custom_user_obj.id)

        except (
            customer.DoesNotExist,
            custom_user.DoesNotExist,
            account_setting.DoesNotExist,
            User.DoesNotExist,
        ) as error:
            logging.error(
                f"customer({customer_id}) trying to give consent but some data does not exist: {error}."
            )
            return JsonResponse(
                {
                    "error": "Customer does not exist.",
                    "error_i18n": "customerDoesNotExist",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as error:
            logging.error(
                f"customer({customer_id}) failed to give consent: Error occured, {error}."
            )
            return JsonResponse(
                {"error": "Internal server error.", "error_i18n": "error500"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Validation
        try:
            # Get the ID to check, if the customer has a parent, use the parent ID, otherwise use the customer ID
            id_to_except = (
                customer_id if not customer_obj.parent else customer_obj.parent_id
            )

            # Re-check if the email/phone number is unique
            if consent_method == "partner_email":
                is_unique = check_contact_uniqueness(
                    consent_destination, "email", id_to_except
                )
                if not is_unique:
                    raise CustomErrorAsDict(
                        {
                            "error": "Email already exists.",
                            "error_i18n": "emailAlreadyExists",
                            "info": consent_destination,
                        }
                    )
            elif consent_method == "partner_sms":
                is_unique = check_contact_uniqueness(
                    consent_destination, "mobile", id_to_except
                )
                if not is_unique:
                    raise CustomErrorAsDict(
                        {
                            "error": "Mobile number already exists.",
                            "error_i18n": "mobileAlreadyExists",
                            "info": consent_destination,
                        }
                    )

            # Check if the customer is an active client of the partner
            customer_is_partner_customer = check_active_client(customer_id)

            is_minor_customer = customer_obj.parent is not None
            parent_is_partner_customer = False

            # Check if the minor's parent is an active client of the partner
            if is_minor_customer:
                parent_id = customer_obj.parent.id
                parent_is_partner_customer = check_active_client(parent_id)

            # Check if customer has active consent
            has_active_consent = consent.objects.filter(
                user_id=customer_id, status="active"
            ).exists()

            # Check already have active consent and perm
            is_fully_active = has_active_consent and customer_is_partner_customer

            # Check minor's parent perm
            if is_minor_customer:
                is_fully_active = is_fully_active and parent_is_partner_customer

            if is_fully_active:
                logging.info(
                    f"customer({customer_id}) try to give consent but already have active consent."
                )
                return JsonResponse(
                    {
                        "message": "Consent has already been given.",
                        "message_i18n": "instruction.alreadyHaveActiveConsent",
                    }
                )

        except CustomErrorAsDict as e:
            logging.error(
                f"customer({customer_id}) failed to give consent while checking contact uniqueness: {e.error}"
            )
            return JsonResponse(
                get_custom_error_dict(e),
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Set customer email/phone number and update verification status
        try:
            if consent_method == "partner_email":
                contact_account_obj.email = consent_destination
                contact_account_obj.is_email_verified = True
                contact_account_setting_obj.default_contact_channel = "email"
            elif consent_method == "partner_sms":
                contact_account_obj.account_mobile = consent_destination
                contact_account_obj.is_account_mobile_verified = True
                contact_account_setting_obj.default_contact_channel = "sms"

            contact_account_obj.save()
            contact_account_setting_obj.save()

        except Exception as error:
            logging.error(
                f"customer({customer_id}) failed to update contact information for consent: Error occurred, {error}."
            )
            return JsonResponse(
                {
                    "error": "Internal server error.",
                    "error_i18n": "error500",
                    "info": str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        if not has_active_consent:
            # Create PDF consent for adult and minor, define running number, default is 01
            try:
                number_of_consents = consent.objects.filter(
                    user_id=customer_id
                ).order_by("created_at")
                last = number_of_consents.last().real_path.split("_")[4][0:2]
                running_number = format(int(last) + 1, "02d")
            except:
                running_number = "01"

            if is_minor_customer:
                real_path = consent_minor_create_pdf(
                    request,
                    customer_id,
                    custom_user_obj,
                    address_obj,
                    custom_user_obj_parent,
                    running_number,
                )
            else:
                real_path = consent_adult_create_pdf(
                    request, customer_id, custom_user_obj, running_number
                )

            use_hash, key = hash_route_to_view_pdf_consent(real_path)
            owner_pwd = LIST_PROTECTED_PDF_PWD[random.randint(0, 4)]

            try:
                system_process_and_encrypt_pdf(
                    real_path=real_path,
                    folder_name="consent",
                    customer_id=customer_id,
                    owner_pwd=owner_pwd,
                )
            except Exception as error:
                logging.error(
                    f"customer({customer_id}) failed to give consent while encrypting modgut consent pdf: Error occurred, {error}."
                )
                return JsonResponse(
                    {
                        "error": "Internal server error.",
                        "error_i18n": "error500",
                        "info": str(error),
                    },
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )

            # Save consent data to the database
            try:
                consent_obj = consent()
                consent_obj.hash_path = use_hash
                consent_obj.key = key
                consent_obj.real_path = real_path
                consent_obj.status = "active"
                consent_obj.version = (
                    "TH02" if custom_user_obj.pref_lang == "thai" else "ENG02"
                )
                consent_obj.user = customer_obj
                consent_obj.consent_date = date.today().strftime("%Y-%m-%d")
                consent_obj.protected_pwd = LIST_PROTECTED_PDF_PWD.index(owner_pwd)
                consent_obj.consent_method = consent_method
                consent_obj.consent_destination = consent_destination
                consent_obj.consent_requester = staff_id
                consent_obj.consent_provider = (
                    customer_obj.parent if is_minor_customer else customer_obj
                )
                consent_obj.consent_type = consent_type
                consent_obj.save()

                logging.info(
                    f"Customer (id:{customer_id}) has successfully given consent."
                )

            except Exception as error:
                logging.error(
                    f"customer({customer_id}) failed to give consent while saving consent data: Error occured, {error}."
                )
                return JsonResponse(
                    {
                        "error": "Internal server error.",
                        "error_i18n": "error500",
                        "info": str(error),
                    },
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )

        try:
            # Create Reg Partner PDF for Adult and Minor customer
            if not customer_is_partner_customer:
                if is_minor_customer:
                    real_path = reg_partner_minor_create_pdf(
                        request,
                        customer_id,
                        custom_user_obj,
                        custom_user_obj_parent,
                        "01",
                    )
                else:
                    real_path = reg_partner_adult_create_pdf(
                        request,
                        customer_id,
                        custom_user_obj,
                        "01",
                    )

                use_hash, key = hash_route_to_view_pdf_consent(real_path)
                owner_pwd = LIST_PROTECTED_PDF_PWD[random.randint(0, 4)]

                system_process_and_encrypt_pdf(
                    real_path=real_path,
                    folder_name="reg_partner",
                    customer_id=customer_id,
                    owner_pwd=owner_pwd,
                )
        except Exception as error:
            logging.error(
                f"customer({customer_id}) failed to give consent while encrypting reg partner pdf: Error occurred, {error}."
            )
            return JsonResponse(
                {
                    "error": "Internal server error.",
                    "error_i18n": "error500",
                    "info": str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        # Updated Partner Permission
        try:
            # For Adult and Minor Customer
            if not customer_is_partner_customer:
                update_unregistered_to_active(
                    staff_obj=staff_obj,
                    customer_id=customer_id,
                    permission_method=consent_method,
                    permission_destination=consent_destination,
                    permission_provider_id=parent_id
                    if is_minor_customer
                    else customer_id,
                    key=key,
                    hash_path=use_hash,
                    real_path=real_path,
                    owner_pwd=LIST_PROTECTED_PDF_PWD.index(owner_pwd),
                    version=(
                        "TH01" if custom_user_obj.pref_lang == "thai" else "ENG01"
                    ),
                )
                logging.info(
                    f"Customer (id:{customer_id}) has successfully update permission for partner."
                )
        except Exception as error:
            logging.error(f"Can't update permission for partner: {error}")
            return JsonResponse(
                {
                    "error": str(error),
                },
            )

        try:
            # Create Reg Partner PDF for Parent
            if is_minor_customer and not parent_is_partner_customer:
                real_path = reg_partner_adult_create_pdf(
                    request,
                    parent_id,
                    custom_user_obj_parent,
                    "01",
                )

                use_hash, key = hash_route_to_view_pdf_consent(real_path)
                owner_pwd = LIST_PROTECTED_PDF_PWD[random.randint(0, 4)]

                system_process_and_encrypt_pdf(
                    real_path=real_path,
                    folder_name="reg_partner",
                    customer_id=parent_id,
                    owner_pwd=owner_pwd,
                )
        except Exception as error:
            logging.error(
                f"Parent of Minor customer (parent_id:{parent_id} customer_id:{customer_id}) failed to give consent while encrypting reg partner pdf: Error occurred, {error}."
            )
            return JsonResponse(
                {
                    "error": "Internal server error.",
                    "error_i18n": "error500",
                    "info": str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        # Updated Partner Permission
        try:
            # Parent
            if is_minor_customer and not parent_is_partner_customer:
                update_unregistered_to_active(
                    staff_obj=staff_obj,
                    customer_id=parent_id,
                    permission_method=consent_method,
                    permission_destination=consent_destination,
                    permission_provider_id=parent_id,
                    key=key,
                    hash_path=use_hash,
                    real_path=real_path,
                    owner_pwd=LIST_PROTECTED_PDF_PWD.index(owner_pwd),
                    version=(
                        "TH01"
                        if custom_user_obj_parent.pref_lang == "thai"
                        else "ENG01"
                    ),
                )
                logging.info(
                    f"Parent of Minor customer (parent_id:{parent_id} customer_id:{customer_id}) has successfully update permission for partner."
                )
        except Exception as error:
            logging.error(f"Can't update permission for partner: {error}")
            return JsonResponse(
                {
                    "error": str(error),
                },
            )

        # Send Email or SMS (G2-3 / G2-4)
        # * BYPASS-ABLE FOR DEVELOPMENT
        if not settings.BYPASS_EXTERNAL_SERVICE:
            # query staff
            staff_obj = User.objects.get(id=staff_id)

            # prepare recipient
            pref_lang, partner_name, affiliate_name, recipient = prepare_recipient(
                requester=None, customer_obj=customer_obj, staff_obj=staff_obj
            )

            try:
                if consent_method == "partner_email":
                    # Send email to customer using celery
                    send_email_corp(
                        mail_template_no="G2-4" if consent_type == "minor" else "G2-3",
                        recipient_email_list=[recipient],
                        pref_lang=pref_lang,
                        sender_id=staff_id,
                        affiliate_name=affiliate_name,
                        partner_name=partner_name,
                        destination=contact_account_obj.email,
                    )

                else:
                    # Send SMS to customer using celery
                    sms_recipient = dict(
                        id=customer_obj.custom_user.id,
                        partner=staff_obj.partner.id,
                    )
                    send_sms_corp(
                        mail_template_no="G2-4" if consent_type == "minor" else "G2-3",
                        recipient=sms_recipient,
                        pref_lang=pref_lang,
                        sender_id=staff_id,
                        affiliate_name=affiliate_name,
                        destination=contact_account_obj.account_mobile,
                    )

            except Exception as e:
                logging.error(f"Can't connect to RabbitMQ. {str(e)}")

        # Send notification to nurse
        try:
            connection = get_redis_connection("default")
            data = json.dumps({"id": customer_id, "token": ws_token})
            connection.publish("notify_consent_responsed", data)
            connection.close()

            return JsonResponse(
                {
                    "message": "Create consent success",
                    "message_i18n": "success.givenConsent",
                }
            )

        except Exception as error:
            # Success but failed to send notification to nurse, return 200 with message
            logging.info(
                f"customer({customer_id}) successfully created consent but failed to send notification to nurse: {error}"
            )
            return JsonResponse(
                {
                    "message": "Create consent success but failed to send notification to nurse.",
                    "message_i18n": "success.givenConsentFailedToNotify",
                }
            )


class ConsentWithdraw(APIView):
    @method_decorator(csrf_protect)
    def put(self, request):
        # Save consent data to the database
        try:
            cid = request.data.get("cid")
            staff_id = request.data.get("staff_id")
            withdrawal_method = request.data.get("withdrawal_method")
            withdrawal_destination = request.data.get("withdrawal_destination")
            consent_obj = consent.objects.get(user_id=cid, status="active")

            if consent_obj:
                consent_obj.status = "archived"
                consent_obj.withdrawn_at = datetime.now()
                consent_obj.withdrawal_requester = staff_id
                consent_obj.withdrawal_destination = withdrawal_destination
                consent_obj.withdrawal_method = withdrawal_method
                consent_obj.save()
                logging.info(
                    f"Customer (id: {cid}) consent are withdrawn by {request.user}."
                )

        except Exception as error:
            logging.error(
                f"customer({cid}) failed to withdraw consent while saving consent data: Error occured, {error}."
            )
            return JsonResponse(
                {
                    "error": "Internal server error.",
                    "error_i18n": "error500",
                    "info": str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        # Send Email or SMS (G2-7 / G2-8)
        # * BYPASS-ABLE FOR DEVELOPMENT
        if not settings.BYPASS_EXTERNAL_SERVICE:
            # customer
            customer_obj = consent_obj.user

            # query staff
            staff_obj = User.objects.get(id=staff_id)

            # prepare recipient
            pref_lang, partner_name, affiliate_name, recipient = prepare_recipient(
                requester=None, customer_obj=customer_obj, staff_obj=staff_obj
            )

            try:
                if withdrawal_method == "partner_email":
                    # Send email to customer using celery
                    send_email_corp(
                        mail_template_no="G2-8" if customer_obj.parent else "G2-7",
                        recipient_email_list=[recipient],
                        pref_lang=pref_lang,
                        sender_id=staff_id,
                        affiliate_name=affiliate_name,
                        partner_name=partner_name,
                        partner_domain_slug=staff_obj.partner.domain_slug,
                        destination=withdrawal_destination,
                    )

                else:
                    # Send SMS to customer using celery
                    sms_recipient = dict(
                        id=customer_obj.custom_user.id,
                        partner=staff_obj.partner.id,
                    )
                    send_sms_corp(
                        mail_template_no="G2-8" if customer_obj.parent else "G2-7",
                        recipient=sms_recipient,
                        pref_lang=pref_lang,
                        sender_id=staff_id,
                        affiliate_name=affiliate_name,
                        destination=str(withdrawal_destination),
                    )

            except Exception as e:
                logging.error(f"Can't connect to RabbitMQ. {str(e)}")

        # 😺 TODO: Send notification to nurse
        try:
            # connection = get_redis_connection("default")
            # data = json.dumps({"id": cid, "token": ""})
            # connection.publish("notify_consent_responsed", data)
            # connection.close()

            return JsonResponse(
                {
                    "message": "Withdraw consent success",
                    "message_i18n": "success.withdrawenConsent",
                }
            )
        except Exception as error:
            # Success but failed to send notification to nurse, return 200 with message
            logging.info(
                f"customer({cid}) successfully withdraw consent but failed to send notification to nurse: {error}"
            )
            return JsonResponse(
                {
                    "message": "Withdraw consent success but failed to send notification to nurse.",
                    "message_i18n": "success.withdrawenConsentFailedToNotify",
                }
            )

    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Handle withdraw consent request from nurse and send a link to customer.
        @param cid: customer's id
        @param destination: customer's contact
        @param channel: consent type (email or mobile)
        """
        try:
            cid = request.data.get("cid")
            destination = request.data.get("destination")
            channel = request.data.get("channel")

            customer_obj = customer.objects.get(pk=cid)

            # Validation
            try:
                if channel == "mobile":
                    consent_method = "partner_sms"
                elif channel == "email":
                    consent_method = "partner_email"

                # Validation must ensure the customer belongs to the same affiliate as the staff sending the request
                is_different_affiliate = not affiliate_customer.objects.filter(
                    customer_id=cid, affiliate=request.user.affiliate
                ).exists()

                if is_different_affiliate:
                    logging.info(
                        f"Customer (id:{cid}) does not belong to the same affiliate as the staff."
                    )
                    return JsonResponse(
                        {
                            "error": "Customer does not belong to the same affiliate as the staff.",
                            "key": "isDifferentAffiliate",
                        },
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Get related objects
                consent_objs = consent.objects.filter(user_id=cid).order_by(
                    "-created_at"
                )

                # Not has any consent but try to request withdraw
                if len(consent_objs) == 0:
                    logging.info(
                        f"Customer (id:{cid}) does not have active consent but request withdraw."
                    )
                    return JsonResponse(
                        {
                            "error": "Customer does not have active consent.",
                            "error_i18n": "noActiveConsent",
                            "key": "noActiveConsent",
                        },
                        status=status.HTTP_404_NOT_FOUND,
                    )

                # Check if customer has withdraw consent already
                latest_consent = consent_objs.first()

                if latest_consent.status == "archived":
                    logging.info(f"Customer (id:{cid}) already has withdraw consent.")
                    return JsonResponse(
                        {
                            "error": "Customer already has withdraw consent.",
                            "error_i18n": "alreadyHasWithdrawConsent",
                        },
                        status=status.HTTP_400_BAD_REQUEST,
                    )
                # ----------------------------------------------------
            except CustomErrorAsDict as e:
                logging.error(
                    f"customer({cid}) failed to withdraw consent while checking if consent_type and destination match the existing consent: {e.error}"
                )
                return JsonResponse(
                    get_custom_error_dict(e),
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Create token for nurse
            token = generate_token_from_uid(request.user.id)

            # Generate url for customer
            url = generate_url_consent_slug(
                user=customer_obj,
                contact=destination,
                consent_method=consent_method,
                staff_id=request.user.id,
                ws_token=token,
            )

            # Send Email or SMS (G2-5 / G2-6)
            # * BYPASS-ABLE FOR DEVELOPMENT
            if not settings.BYPASS_EXTERNAL_SERVICE:
                # prepare recipient
                pref_lang, partner_name, affiliate_name, recipient = prepare_recipient(
                    requester=request, customer_obj=customer_obj
                )

                try:
                    if consent_method == "partner_email":
                        # Send email to customer using celery
                        send_email_corp(
                            mail_template_no="G2-6" if customer_obj.parent else "G2-5",
                            recipient_email_list=[recipient],
                            pref_lang=pref_lang,
                            sender_id=request.user.id,
                            affiliate_name=affiliate_name,
                            partner_name=partner_name,
                            url=f"{settings.CSRF_TRUSTED_ORIGINS[0]}/consent/withdraw/{url}",
                            partner_domain_slug=request.user.partner.domain_slug,
                            destination=destination,
                        )

                    else:
                        # Send SMS to customer using celery
                        sms_recipient = dict(
                            id=customer_obj.custom_user.id,
                            partner=request.user.partner.id,
                        )
                        send_sms_corp(
                            mail_template_no="G2-6" if customer_obj.parent else "G2-5",
                            recipient=sms_recipient,
                            pref_lang=pref_lang,
                            sender_id=request.user.id,
                            affiliate_name=affiliate_name,
                            url=f"{settings.CSRF_TRUSTED_ORIGINS[0]}/consent/withdraw/{url}",
                            destination=destination,
                        )

                except Exception as e:
                    logging.error(f"Can't connect to RabbitMQ. {str(e)}")

            response_body = {"token": token}
            if settings.BYPASS_EXTERNAL_SERVICE:
                response_body.update({"url": url})

            logging.info(
                f"Nurse {request.user} is requesting withdraw consent to customer (id:{cid}) on {channel} ({destination}). [{url}]"
            )
            return JsonResponse(response_body)

        except customer.DoesNotExist:
            logging.error(
                f"ser({request.user}) failed to request withdraw consent to customer({cid}) because customer does not exist."
            )
            return JsonResponse(
                {
                    "error": "Customer does not exist.",
                    "error_i18n": "customerDoesNotExist",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except CustomErrorAsDict as e:
            logging.error(
                f"user({request.user}) failed to request withdraw consent to customer({cid}) because {e.error}"
            )
            return JsonResponse(
                get_custom_error_dict(e),
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:
            # logging.error(f"Error at consent request: {error}")
            logging.error(
                f"user({request.user}) failed to request withdraw consent to customer({cid}). Error occured, {error}."
            )
            return JsonResponse(
                {"error": "Internal server error.", "error_i18n": "error500"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class ConsentInfo(APIView):
    def get(self, request):
        """
        Get customer's consent document.
        @param user_id: customer's id
        @param test_kit_code: test kit code (hash_code)
        """
        try:
            # Get parameters from url
            user_id = request.query_params.get("user_id", None)
            test_kit_code = request.query_params.get("test_kit_code", None)

            # On no `user_id`, get `user_id` from `test_kit_code`, otherwise use `user_id`
            if user_id is None and test_kit_code is not None:
                lab_test_obj = lab_test.objects.get(hash_code=test_kit_code)
                user_id = lab_test_obj.custom_user.user_id.id

            # make user_id to int
            user_id = int(user_id)

            # Check if the customer is an active client of the partner
            is_active_client = check_active_client(user_id)
            if not is_active_client:
                logging.error(
                    f"Cannot get consent info: Customer (id:{user_id}) is not an active client of the partner."
                )
                return JsonResponse(
                    {
                        "error": "Customer is not an active client of the partner.",
                        "error_i18n": "isNotActiveClient",
                    },
                    status=status.HTTP_404_NOT_FOUND,
                )

            # Get related objects
            consent_objs = consent.objects.filter(user_id=user_id).order_by(
                "-created_at"
            )

            active_consent_obj = consent_objs.filter(status="active").first()
            customer_obj = customer.objects.get(id=user_id)
            custom_user_obj = custom_user.objects.get(user_id=customer_obj)

            # Get consent from lab_test
            if test_kit_code is not None:
                active_consent_obj = lab_test_obj.consent

            # If customer has active consent, return consent info
            if active_consent_obj:
                # Check if consent file is store in this system
                is_consent_store_in_sys = check_is_store_in_system(
                    active_consent_obj.real_path
                )

                # If not store in this system, create and encrypt pdf
                if not is_consent_store_in_sys:
                    logging.info(
                        "Creating PDF file for an active consent which not store in this system ..."
                    )

                    # Define running number, default is 01
                    amount_consent = consent.objects.filter(user_id=user_id).order_by(
                        "created_at"
                    )
                    last = amount_consent.last().real_path.split("_")[4][0:2]
                    running_number = format(int(last), "02d")

                    # Get owner password
                    owner_pwd = LIST_PROTECTED_PDF_PWD[
                        int(active_consent_obj.protected_pwd)
                    ]

                    # Create PDF consent for adult
                    real_path = (
                        consent_adult_create_pdf(
                            request,
                            user_id,
                            custom_user_obj,
                            running_number,
                            active_consent_obj.consent_date,
                            version=active_consent_obj.version,
                        )
                        if customer_obj.parent is None
                        else consent_minor_create_pdf(
                            request,
                            user_id,
                            custom_user_obj,
                            address.objects.get(custom_user_id_id=custom_user_obj.id),
                            custom_user.objects.get(user_id=customer_obj.parent_id),
                            running_number,
                            active_consent_obj.consent_date,
                            version=active_consent_obj.version,
                        )
                    )

                    try:
                        system_process_and_encrypt_pdf(
                            real_path=real_path,
                            folder_name="consent",
                            customer_id=user_id,
                            owner_pwd=owner_pwd,
                        )
                    except Exception as error:
                        logging.error(
                            f"customer({user_id}) failed to give consent while encrypting modgut consent pdf: Error occurred, {error}."
                        )
                        return JsonResponse(
                            {
                                "error": "Internal server error.",
                                "error_i18n": "error500",
                                "info": str(error),
                            },
                            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                        )

                if request.user:
                    logging.info(
                        f"Response the consent information to the nurse({request.user.id})"
                    )
                else:
                    logging.info(
                        f"Response the consent information to the customer({user_id})"
                    )

            # If customer does not have active consent, return `None`
            else:
                logging.info(f"Customer (id:{user_id}) does not have active consent.")
                return JsonResponse(
                    {
                        "error": "Customer does not have active consent.",
                        "error_i18n": "noActiveConsent",
                        "key": "noActiveConsent",
                    },
                    status=status.HTTP_404_NOT_FOUND,
                )

            is_minor_customer = customer_obj.parent is not None
            reg_partner_data = None
            parent_reg_partner_data = None

            if check_active_client(user_id):
                active_permission_obj = register_with_partner.objects.get(
                    customer_id=user_id, partner_id=settings.PARTNER_ID
                )

                # Check if reg partner file is store in this system
                is_reg_partner_store_in_sys = check_is_store_in_system(
                    active_permission_obj.real_path
                )

                # If not store in this system, create and encrypt pdf
                if not is_reg_partner_store_in_sys:
                    logging.info(
                        "Creating reg partner PDF file which not store in this system ..."
                    )

                    # Get owner password
                    owner_pwd = LIST_PROTECTED_PDF_PWD[
                        int(active_permission_obj.protected_pwd)
                    ]

                    # Create PDF reg partner for adult and minor customer
                    if is_minor_customer:
                        real_path = reg_partner_minor_create_pdf(
                            request,
                            user_id,
                            custom_user_obj,
                            custom_user.objects.get(user_id=customer_obj.parent_id),
                            "01",
                            active_permission_obj.permission_date,
                        )
                    else:
                        real_path = reg_partner_adult_create_pdf(
                            request,
                            user_id,
                            custom_user_obj,
                            "01",
                            active_permission_obj.permission_date,
                        )

                    try:
                        system_process_and_encrypt_pdf(
                            real_path=real_path,
                            folder_name="reg_partner",
                            customer_id=user_id,
                            owner_pwd=owner_pwd,
                        )
                    except Exception as error:
                        logging.error(
                            f"customer({user_id}) failed to give consent while encrypting modgut consent pdf: Error occurred, {error}."
                        )
                        return JsonResponse(
                            {
                                "error": "Internal server error.",
                                "error_i18n": "error500",
                                "info": str(error),
                            },
                            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                        )

                if request.user:
                    logging.info(
                        f"Response the reg partner information to the nurse({request.user.id})"
                    )
                else:
                    logging.info(
                        f"Response the reg partner information to the customer({user_id})"
                    )

                reg_partner_data = RegPartnerSerializer(active_permission_obj).data

            # If not active client
            else:
                logging.error(
                    f"customer({user_id}) Customer is not an active client of this partner."
                )
                return JsonResponse(
                    {
                        "error": "Customer is not an active client of this partner",
                        "error_i18n": "isNotActiveClient",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if is_minor_customer and check_active_client(customer_obj.parent.id):
                parent_active_permission_obj = register_with_partner.objects.get(
                    customer_id=customer_obj.parent.id, partner_id=settings.PARTNER_ID
                )

                # Check if reg partner file is store in this system
                is_parent_reg_partner_store_in_sys = check_is_store_in_system(
                    parent_active_permission_obj.real_path
                )

                # If not store in this system, create and encrypt pdf
                if not is_parent_reg_partner_store_in_sys:
                    logging.info(
                        "Creating reg partner PDF (for parent) file which not store in this system ..."
                    )

                    # Get owner password
                    owner_pwd = LIST_PROTECTED_PDF_PWD[
                        int(parent_active_permission_obj.protected_pwd)
                    ]

                    # Create PDF reg partner for adult and minor customer
                    real_path = reg_partner_adult_create_pdf(
                        request,
                        customer_obj.parent.id,
                        custom_user.objects.get(user_id=customer_obj.parent_id),
                        "01",
                        parent_active_permission_obj.permission_date,
                    )

                    try:
                        system_process_and_encrypt_pdf(
                            real_path=real_path,
                            folder_name="reg_partner",
                            customer_id=customer_obj.parent.id,
                            owner_pwd=owner_pwd,
                        )
                    except Exception as error:
                        logging.error(
                            f"parent({customer_obj.parent.id}) of customer({user_id}) failed to give consent while encrypting modgut consent pdf: Error occurred, {error}."
                        )
                        return JsonResponse(
                            {
                                "error": "Internal server error.",
                                "error_i18n": "error500",
                                "info": str(error),
                            },
                            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                        )

                if request.user:
                    logging.info(
                        f"Response the reg partner information to the nurse({request.user.id})"
                    )
                else:
                    logging.info(
                        f"Response the reg partner information to the customer({user_id})"
                    )

                parent_reg_partner_data = RegPartnerSerializer(
                    parent_active_permission_obj
                ).data

            # If parent not active client
            elif is_minor_customer and not check_active_client(customer_obj.parent.id) and test_kit_code is None:
                logging.error(
                    f"parent({customer_obj.parent.id}) of customer({user_id}) is not an active client of this partner."
                )
                return JsonResponse(
                    {
                        "error": "Customer is not an active client of this partner",
                        "error_i18n": "consentGrantedButAccessRestricted",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            consent_data = ConsentSerializer(active_consent_obj).data

            return JsonResponse(
                {
                    "consent": consent_data,
                    "reg_partner": reg_partner_data,
                    "parent_reg_partner": parent_reg_partner_data,
                }
            )

        except lab_test.DoesNotExist:
            logging.error(
                f"Cannot get consent info: Test kit (hash_code: {test_kit_code}) does not exist and user ID is not provided."
            )
            return JsonResponse(
                {
                    "error": "Test kit does not exist and user ID is not provided.",
                    "error_i18n": "cannotGetConsentStatus",
                    "info": "Test kit does not exist and user ID is not provided.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as error:
            logging.error(f"Error at get consent info: {error}")
            return JsonResponse(
                {
                    "error": "Internal server error.",
                    "error_i18n": "error500",
                    "info": str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class ActiveConsent(APIView):
    def get(self, request):
        """
        Get customer's active consent status.
        @param user_id: customer's id
        @param test_kit_code: test kit code (hash_code)
        """
        try:
            # Get parameters from url
            user_id = request.query_params.get("user_id", None)
            test_kit_code = request.query_params.get("test_kit_code", None)

            # On no `user_id`, get `user_id` from `test_kit_code`
            if user_id is None and test_kit_code is not None:
                lab_test_obj = lab_test.objects.get(hash_code=test_kit_code)
                user_id = lab_test_obj.custom_user.user_id.id

            # Get active consent, set `is_active` to `True` if exist, otherwise `False`
            consent_objs = consent.objects.filter(
                user_id=user_id, status="active"
            ).order_by("-created_at")
            is_active = len(consent_objs) > 0

            logging.info(
                f"System was checking for active consent of customer (id: {user_id})."
            )
            return JsonResponse({"is_active": is_active})

        except lab_test.DoesNotExist:
            logging.error(
                f"Cannot get consent info: Test kit (hash_code: {test_kit_code}) does not exist and user ID is not provided."
            )
            return JsonResponse(
                {
                    "error": "Test kit does not exist and user ID is not provided.",
                    "error_i18n": "cannotGetConsentStatus",
                    "info": "Test kit does not exist and user ID is not provided.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as error:
            logging.error(f"Error at get consent info: {error}")
            return JsonResponse(
                {
                    "error": "Internal server error.",
                    "error_i18n": "error500",
                    "info": str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


def get_report_consent(request, report_hash, report_name):
    if request.method == "GET":
        pdf_obj = get_object_or_404(
            consent, hash_path=report_hash, real_path=report_name
        )
        pdf_path = pdf_obj.real_path

        if settings.DEBUG:
            # Serve file directly
            f = open(
                os.path.join(settings.BASE_DIR, "protected/client/", pdf_path), "rb"
            )
            return FileResponse(f)

        # Tell NGINX to serve file
        response = HttpResponse()
        response["X-Accel-Redirect"] = "/protected/client/" + pdf_path
        response["Content-Type"] = "application/pdf"
        return response


def get_report_reg_partner(request, report_hash, report_name):
    if request.method == "GET":
        pdf_obj = get_object_or_404(
            register_with_partner, hash_path=report_hash, real_path=report_name
        )
        pdf_path = pdf_obj.real_path

        if settings.DEBUG:
            # Serve file directly
            f = open(
                os.path.join(settings.BASE_DIR, "protected/client/", pdf_path), "rb"
            )
            return FileResponse(f)

        # Tell NGINX to serve file
        response = HttpResponse()
        response["X-Accel-Redirect"] = "/protected/client/" + pdf_path
        response["Content-Type"] = "application/pdf"
        return response
