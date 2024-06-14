from django.conf import settings
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.forms.models import model_to_dict


from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from app_utils.decorators import any_permission_required
from app_utils.notifications import notify_users
from app_utils.id import generate_id
from app_utils.query_request import filter_by_parts, get_query_limit
from app_utils.error import CustomErrorAsDict, get_custom_error_dict
from app_utils.send_email_partner import send_email_corp
from .utils import (
    ADMIN_ROLES,
    AFFILIATE_ROLES,
    MODGUT_ROLES,
    ADMIN_UNIT_ROLES,
    S1_RESERVED_ROLES,
    SYSTEM_ROLES_PRIORITY,
    check_permission,
    format_roles_object,
    generate_username_from_email,
    get_display_roles,
    get_role_maximum_accounts,
    get_system_roles,
    has_higher_role,
    is_exactly_ssa,
)

from authentication.decorators import permission_required

from account.validations.account import validate_account_info, validate_maximum_accounts

from account.serializers import AccountSerializer
from affiliate.serializers import AffiliateSerializer

from django.contrib.auth.models import Group
from affiliate.models import affiliate
from account.models import display_role, user_display_role
from partner.models import partner

import logging
import json

User = get_user_model()
logging = logging.getLogger(__name__)


class AccountInfo(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    @method_decorator(any_permission_required(["view_staff_account", "view_profile"]))
    def get(self, request):
        """
        Get account info of staff
        """
        try:
            staff_id = request.query_params.get("staff_id")

            # Validate permission
            # * If requester not has view_staff_account permission and try to get other staff's profile
            if (
                not check_permission(request.user, ["view_staff_account"])
                and staff_id != request.user.id
            ):
                raise CustomErrorAsDict(
                    {
                        "error": "Cannot view other staff's profile",
                        "error_i18n": "permissionDeniedViewAccount",
                    }
                )
            # * If requester not has get_profile permission and try to get their profile
            elif (
                not check_permission(request.user, ["view_profile"])
                and staff_id == request.user.id
            ):
                raise CustomErrorAsDict(
                    {
                        "error": "Cannot view profile",
                        "error_i18n": "permissionDeniedViewProfile",
                    }
                )

            # Get staff info
            if request.user.belong_admin_unit:
                staff_obj = User.objects.get(id=staff_id, partner=settings.PARTNER_ID)
            else:
                staff_obj = User.objects.get(
                    id=staff_id,
                    partner=settings.PARTNER_ID,
                    affiliate=request.user.affiliate,
                )

            # Validate getting admin's profile
            # * If requester is not admin and try to get admin's profile
            if not request.user.belong_admin_unit and staff_obj.belong_admin_unit:
                raise CustomErrorAsDict(
                    {
                        "error": "Cannot view admin's profile",
                        "error_i18n": "permissionDeniedViewAdminProfile",
                    }
                )

            # Serialize data
            staff_info = AccountSerializer(staff_obj).data

            logging.info(
                f"user '{request.user}' was searching for info of staff `{staff_info['first_name']} {staff_info['last_name']}`."
            )
            return JsonResponse(staff_info, status=status.HTTP_200_OK)

        except PermissionError as e:
            logging.error(f"Permission Denied: {str(e)}")
            return JsonResponse({"message": str(e)}, status=status.HTTP_403_FORBIDDEN)

        except User.DoesNotExist:
            logging.error(
                f"user({request.user}) was searching for info of staff(id: {staff_id}) but not found."
            )
            return JsonResponse(
                {
                    "error": "Staff not found",
                    "error_i18n": "staffNotFound",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except CustomErrorAsDict as e:
            logging.error(
                f"user({request.user}) was searching for info of staff(id: {staff_id}) but: {e.error}."
            )
            return JsonResponse(
                get_custom_error_dict(e), status=status.HTTP_400_BAD_REQUEST
            )

        except Exception as e:
            logging.error(e)
            return JsonResponse(
                {
                    "error": "Error occured while getting account info of staff",
                    "error_i18n": "getStaffInfo",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    @method_decorator(permission_required("create_staff_account"))
    def post(self, request):
        """
        Create new staff(s)
        """
        try:
            new_staffs = request.data.get("new_staffs")
            affiliate_id = request.data.get("affiliate_id", None)

            # Get system roles of staffs
            system_roles = []
            for staff in new_staffs:
                system_roles.extend(get_system_roles(staff))

            # Count number of each role
            new_staff_role_counts = {}
            for role in system_roles:
                new_staff_role_counts[role] = new_staff_role_counts.get(role, 0) + 1

            # Validate maximum number of accounts
            role_reached_maximum = None
            affiliate_objs = affiliate.objects.filter(id=affiliate_id)
            affiliate_obj = affiliate_objs[0] if len(affiliate_objs) else None
            for role, count in new_staff_role_counts.items():
                if not validate_maximum_accounts(count, role, affiliate_obj):
                    role_reached_maximum = role
                    break
            if role_reached_maximum:
                raise CustomErrorAsDict(
                    {
                        "error": f"Reached maximum number of accounts for {role_reached_maximum} roles.",
                        "error_i18n": "reachedRoleMaximumAccount",
                        "info": role_reached_maximum,
                    }
                )

            # Validate existing accounts by email
            existing_emails = User.objects.filter(
                email__in=list(map(lambda s: s["email"], new_staffs))
            )
            if len(existing_emails):
                raise CustomErrorAsDict(
                    {
                        "error": "Some staffs already have existing accounts.",
                        "error_i18n": "existingAccounts",
                        "info": ", ".join(
                            list(map(lambda e: e.email, existing_emails))
                        ),
                    }
                )

            new_staff_list = []
            for staff in new_staffs:
                # Related model objects
                partner_obj = partner.objects.get(id=settings.PARTNER_ID)
                display_role_objs = display_role.objects.filter(
                    partner=partner_obj, name__in=get_display_roles(staff)
                )

                # Generated & Formatted data
                username = generate_username_from_email(staff["email"])
                inter_call_code = staff["inter_call_code"] or None
                account_mobile = staff["account_mobile"] or None
                belong_admin_unit = any(
                    map(lambda r: r in ADMIN_UNIT_ROLES, get_system_roles(staff))
                )

                # Create new staff
                new_user = User(
                    id=generate_id(f"{partner_obj.domain_slug.upper()}_U", User),
                    first_name=staff["first_name"],
                    middle_name=staff["middle_name"],
                    last_name=staff["last_name"],
                    email=staff["email"],
                    inter_call_code=inter_call_code,
                    account_mobile=account_mobile,
                    affiliate=affiliate_obj,
                    partner=partner_obj,
                    username=username,
                    is_active=True, # Always create an active account
                    belong_admin_unit=belong_admin_unit,
                )
                new_user.set_unusable_password()

                # change obj type to dict for pass as parameter to RabbitMQ and Celery
                new_staff_list.append(model_to_dict(new_user))

                # Create new user_display_role relation
                user_display_role_objs = []
                for display_role_obj in display_role_objs:
                    user_display_role_objs.append(
                        user_display_role(user=new_user, display_role=display_role_obj)
                    )

                # Save all created objects
                new_user.save()
                for user_display_role_obj in user_display_role_objs:
                    user_display_role_obj.save()

            # * BYPASS-ABLE FOR DEVELOPMENT
            notified_account = False
            if not settings.BYPASS_EXTERNAL_SERVICE:
                send_email_corp(
                    mail_template_no="G1-1B",
                    recipient_email_list=new_staff_list,
                    pref_lang=partner_obj.B1_email_notification_language,
                    sender_id=request.user.id,
                    partner_name=(
                        partner_obj.name_en
                        if partner_obj.B1_email_notification_language == "english"
                        else partner_obj.name_th
                    ),
                    partner_domain_slug=partner_obj.domain_slug,
                )
                notified_account = True

            logging.info(
                f"user '{request.user}' was creating {len(new_staffs)} new staff(s)."
            )
            return JsonResponse(
                {"new_staff_length": len(new_staffs), "notified": notified_account},
                status=status.HTTP_200_OK,
            )

        except PermissionError as e:
            logging.error(f"Permission Denied: {str(e)}")
            return JsonResponse({"message": str(e)}, status=status.HTTP_403_FORBIDDEN)

        except CustomErrorAsDict as e:
            logging.error(f"Cannot create new staff: {e.error}")
            return JsonResponse(
                get_custom_error_dict(e), status=status.HTTP_400_BAD_REQUEST
            )

        except Exception as e:
            logging.error(f"Error occured on create new staff accounts: {e}")
            return JsonResponse(
                {
                    "error": "Error occured while getting account info of staff",
                    "error_i18n": "getStaffInfo",
                    "info": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    @method_decorator(any_permission_required(["edit_staff_account", "edit_profile"]))
    def put(self, request):
        """
        Update staff info
        """

        # Get data
        staff_id = request.data.get("staff_id", request.user.id)
        first_name = request.data.get("first_name")
        middle_name = request.data.get("middle_name")
        last_name = request.data.get("last_name")
        email = request.data.get("email")
        inter_call_code = request.data.get("inter_call_code")
        account_mobile = request.data.get("account_mobile")
        affiliate_id = request.data.get("affiliate_id")
        roles = request.data.get("roles")
        is_active = request.data.get("is_active")

        try:
            # Validate role's permission
            # * If requester doesn't have edit_staff_account permission and try to edit other staff's profile
            if (
                not check_permission(request.user, ["edit_staff_account"])
                and staff_id != request.user.id
            ):
                raise CustomErrorAsDict(
                    {
                        "error": "Cannot edit other staff's profile",
                        "error_i18n": "permissionDeniedEditAccount",
                    }
                )
            # * If requester doesn't have edit_profile permission and try to edit his/her profile
            elif (
                not check_permission(request.user, ["edit_profile"])
                and staff_id == request.user.id
            ):
                raise CustomErrorAsDict(
                    {
                        "error": "Cannot edit profile",
                        "error_i18n": "permissionDeniedEditProfile",
                    }
                )

            # Validate data
            update_col = {
                "first_name": first_name,
                "middle_name": middle_name,
                "last_name": last_name,
                "email": email,
                "inter_call_code": inter_call_code,
                "account_mobile": account_mobile,
                "affiliate_id": affiliate_id,
                "roles": roles,
                "is_active": is_active,
            }
            validate_account_info(update_col)

            # [Validate] staff's account in a same affiliate or partner
            account_user_obj = User.objects.get(id=staff_id)
            if (
                request.user.belong_admin_unit
                and account_user_obj.partner != request.user.partner
            ) or (
                not request.user.belong_admin_unit
                and account_user_obj.affiliate != request.user.affiliate
            ):
                raise CustomErrorAsDict(
                    {
                        "error": "Cannot edit staff account in a different partner or affiliate",
                        "error_i18n": "editAccountDifferentPartnerOrAffiliate",
                    }
                )

            # [Validate] edit other staff's account has higher role
            base_account = AccountSerializer(request.user).data
            target_account = AccountSerializer(account_user_obj).data
            if (
                staff_id != request.user.id
                and request.user.belong_admin_unit
                and not has_higher_role(base_account, target_account)
            ):
                raise CustomErrorAsDict(
                    {
                        "error": "Cannot edit staff account with higher role",
                        "error_i18n": "editAccountWithHigherRole",
                    }
                )

            # query old email (for validate changed of email)
            previous_email = account_user_obj.email

            # Validate existing accounts by `email` and `account_mobile`
            existing_emails = (
                User.objects.filter(email=email)
                .exclude(id=staff_id)
                .exclude(email=None)
            )
            if len(existing_emails):
                raise CustomErrorAsDict(
                    {
                        "error": "Email already exists",
                        "error_i18n": "emailExist",
                        "info": email,
                    }
                )
            existing_account_mobiles = (
                User.objects.filter(account_mobile=account_mobile)
                .exclude(id=staff_id)
                .exclude(account_mobile=None)
            )
            if len(existing_account_mobiles):
                raise CustomErrorAsDict(
                    {
                        "error": "Mobile number already exists",
                        "error_i18n": "mobileExist",
                        "info": account_mobile,
                    }
                )

            # Validate maximum number of accounts
            current_system_roles = list(
                user_display_role.objects.filter(user=account_user_obj).values_list(
                    "display_role__role__name", flat=True
                )
            )
            new_system_roles = list(map(lambda r: r["system_role"], roles))
            role_reached_maximum = None
            current_affiliate_obj = account_user_obj.affiliate
            new_affiliate_obj = affiliate.objects.filter(id=affiliate_id).first()
            is_same_affiliate = (
                current_affiliate_obj.id == new_affiliate_obj.id
                if current_affiliate_obj and new_affiliate_obj
                else True
            )
            for role in new_system_roles:
                # Validate maximum account of new role for
                # * Is a new admin role
                # * Or, is a new affiliate role on both same affiliate and different affiliate
                # * Or, is an existing affiliate role but different affiliate
                is_new_admin_role = (
                    role in ADMIN_ROLES and role not in current_system_roles
                )
                is_new_affiliate_role = (
                    role in AFFILIATE_ROLES and role not in current_system_roles
                )
                is_existing_affiliate_role = (
                    role in AFFILIATE_ROLES and role in current_system_roles
                )
                
                if (
                    is_new_admin_role
                    or is_new_affiliate_role
                    or (is_existing_affiliate_role and not is_same_affiliate)
                ) and not validate_maximum_accounts(1, role, new_affiliate_obj, is_active):
                    role_reached_maximum = role
                    break
            if role_reached_maximum:
                raise CustomErrorAsDict(
                    {
                        "error": f"Reached maximum number of accounts for {role_reached_maximum} role.",
                        "error_i18n": "reachedRoleMaximumAccount",
                        "info": role_reached_maximum,
                    }
                )

            # Update data
            account_user_obj.first_name = first_name
            account_user_obj.middle_name = middle_name
            account_user_obj.last_name = last_name
            account_user_obj.email = email
            account_user_obj.inter_call_code = inter_call_code
            account_user_obj.account_mobile = account_mobile
            account_user_obj.is_active = is_active

            # Update affiliate
            affiliate_obj = (
                affiliate.objects.filter(id=affiliate_id).first()
                or request.user.affiliate
                if affiliate_id
                else None
            )
            account_user_obj.affiliate = affiliate_obj

            # Manage display role
            partner_obj = partner.objects.get(id=int(settings.PARTNER_ID))
            old_display_role_objs = user_display_role.objects.filter(
                user=account_user_obj
            )
            new_display_role_objs = display_role.objects.filter(
                partner=partner_obj, name__in=get_display_roles(update_col)
            )

            # Add new display role that not in old display role
            exactly_new_display_role_objs = new_display_role_objs.exclude(
                id__in=old_display_role_objs.values_list("display_role", flat=True)
            )
            for new_obj in exactly_new_display_role_objs:
                user_display_role.objects.create(
                    user=account_user_obj, display_role=new_obj
                )

            # Remove old display role that not in new display role
            no_longer_display_role_objs = user_display_role.objects.filter(
                user=account_user_obj
            ).exclude(display_role__in=new_display_role_objs)
            for no_longer_obj in no_longer_display_role_objs:
                no_longer_obj.delete()

            # Check belong admin unit
            account_user_data = AccountSerializer(account_user_obj).data
            belong_admin_unit = any(
                map(lambda r: r in ADMIN_ROLES, get_system_roles(account_user_data))
            )
            account_user_obj.belong_admin_unit = belong_admin_unit

            # Save all changes
            account_user_obj.save()

            # Send notification the account if edited by user who `belong_admin_unit` is True
            # If the account's email is changed, send notification to the account
            notified_account = False
            if request.user.belong_admin_unit:
                notify_users(
                    request.user,
                    [account_user_obj.id],
                    "G1-4B",
                    [request.user.partner.name_en, request.user.partner.name_th],
                )

                if previous_email != email:
                    notify_users(
                        request.user,
                        [account_user_obj.id],
                        "G1-5B",
                        [
                            request.user.partner.name_en,
                            request.user.partner.name_th,
                            email,
                        ],
                    )

                notified_account = True

            # * BYPASS-ABLE FOR DEVELOPMENT
            if not settings.BYPASS_EXTERNAL_SERVICE:
                send_email_corp(
                    mail_template_no="G1-4B",
                    recipient_email_list=[model_to_dict(account_user_obj)],
                    pref_lang=partner_obj.B1_email_notification_language,
                    sender_id=request.user.id,
                    partner_name=(
                        partner_obj.name_en
                        if partner_obj.B1_email_notification_language == "english"
                        else partner_obj.name_th
                    ),
                    updated_at=account_user_obj.updated_at.strftime("%d/%m/%Y %X"),
                )

                if previous_email != email:
                    send_email_corp(
                        mail_template_no="G1-5B",
                        recipient_email_list=[model_to_dict(account_user_obj)],
                        pref_lang=partner_obj.B1_email_notification_language,
                        sender_id=request.user.id,
                        new_email=email,
                        partner_name=(
                            partner_obj.name_en
                            if partner_obj.B1_email_notification_language == "english"
                            else partner_obj.name_th
                        ),
                        updated_at=account_user_obj.updated_at.strftime("%d/%m/%Y %X"),
                    )
                notified_account = True

            logging.info(
                f"user '{request.user}' was editing staff ('id: {staff_id}') info."
            )
            return JsonResponse(
                {"notified": notified_account}, status=status.HTTP_200_OK
            )

        except PermissionError as e:
            logging.error(f"Permission Denied: {str(e)}")
            return JsonResponse(
                {"error": str(e), "error_i18n": "permissionDenied"},
                status=status.HTTP_403_FORBIDDEN,
            )

        except ValueError as e:
            logging.error(f"Invalid account info to update: {str(e)}")
            return JsonResponse(
                {"error": str(e), "error_i18n": "invalidStaffProfile", "info": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )

        except CustomErrorAsDict as e:
            logging.error(f"Cannot update account info: {e.error}")
            return JsonResponse(
                get_custom_error_dict(e),
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Cannot update account info: {str(e)}")
            return JsonResponse(
                {
                    "error": "Error occured while updating account info",
                    "error_i18n": "updateStaffInfo",
                    "info": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class CurrentAccountInfo(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get current account info
        """
        try:
            # Get roles in form of {display_role: string, system_role: string}[]
            roles = user_display_role.objects.filter(user=request.user).values_list(
                "display_role__name", "display_role__role__name"
            )
            roles = format_roles_object(roles)
            # Sort roles by system_role priority
            roles = sorted(
                roles, key=lambda role: SYSTEM_ROLES_PRIORITY.index(role["system_role"])
            )

            return JsonResponse(
                {
                    "id": request.user.id,
                    "username": request.user.username,
                    "email": request.user.email,
                    "first_name": request.user.first_name,
                    "middle_name": request.user.middle_name,
                    "last_name": request.user.last_name,
                    "roles": json.loads(json.dumps(roles)),
                    "partner_id": request.user.partner.id,
                    "affiliate": (
                        AffiliateSerializer(request.user.affiliate).data
                        if request.user.affiliate
                        else None
                    ),
                    "permissions": list(request.user.get_all_permissions()),
                    "has_password": request.user.has_usable_password(),
                    "belong_admin_unit": request.user.belong_admin_unit,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            logging.error(f"Cannot get current account info: {str(e)}")
            return JsonResponse({}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class StaffList(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            # Get all staffs
            # * If requester belong to admin (belong_admin_unit) then get all staffs,
            # * otherwise get staffs under requester's affiliate
            if request.user.belong_admin_unit:
                staffs = User.objects.filter(partner=settings.PARTNER_ID)
            else:
                staffs = User.objects.filter(affiliate=request.user.affiliate)

            # Serialize data
            staffs_data = AccountSerializer(staffs, many=True).data

            # Specific filter by query params: role_id, affiliate
            affiliate_id = request.query_params.get("affiliate_id", None)
            affiliate_obj = (
                affiliate.objects.get(id=affiliate_id) if affiliate_id else None
            )
            role_id = request.query_params.get("role_id", None)
            role_str = Group.objects.get(id=role_id).name if role_id else None

            # Filter by affiliate
            staffs_data = (
                list(
                    filter(
                        lambda staff: (
                            staff["affiliate"]["name_en"] == affiliate_obj.name_en
                            if staff["affiliate"]
                            else False
                        ),
                        staffs_data,
                    )
                )
                if affiliate_obj
                else staffs_data
            )

            # Filter by role
            staffs_data = (
                list(
                    filter(
                        lambda staff: role_str in get_system_roles(staff), staffs_data
                    )
                )
                if role_str
                else staffs_data
            )

            # ! Filter out the staff who is exactly "Super Super Admin"
            staffs_data = list(
                filter(
                    lambda staff: not is_exactly_ssa(get_system_roles(staff)),
                    staffs_data,
                )
            )

            # Sort staffs by system_role priority using his/her first system_role
            staffs_data = sorted(
                staffs_data,
                key=lambda staff: SYSTEM_ROLES_PRIORITY.index(
                    get_system_roles(staff)[0]
                ),
            )

            # Filter by search query and limit
            fields = [
                "id",
                "first_name",
                "middle_name",
                "last_name",
                "roles",
                "affiliate",
                "email",
                "inter_call_code",
                "account_mobile",
                "is_active",
            ]
            staffs_data = filter_by_parts(staffs_data, request, fields)
            staffs_data = get_query_limit(staffs_data, request)

            logging.info(
                f"user '{request.user}' was searching staff list and return {len(staffs_data)} rows."
            )
            return JsonResponse(staffs_data, safe=False)

        except Exception as e:
            logging.error(e)
            return JsonResponse(
                {
                    "error": "Error occured while getting list of staffs",
                    "error_i18n": "getStaffList",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class StaffRole(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            partner_obj = partner.objects.get(id=int(settings.PARTNER_ID))

            # Get system roles
            if request.user.belong_admin_unit:
                system_role_objs = Group.objects.all()
            else:
                system_role_objs = Group.objects.all().exclude(name__in=ADMIN_ROLES)

            # Create list of roles
            roles = []
            for each_sys_role in system_role_objs:
                display_role_objs = display_role.objects.filter(
                    role=each_sys_role, partner=partner_obj
                )
                system = each_sys_role.name
                if not len(display_role_objs):
                    roles.append({"display_role": "", "system_role": system})
                else:
                    for each_display_role in display_role_objs:
                        display = each_display_role.name
                        roles.append({"display_role": display, "system_role": system})

            # Sort roles by system_role priority
            roles = sorted(
                roles,
                key=lambda role: -SYSTEM_ROLES_PRIORITY.index(role["system_role"]),
            )

            return JsonResponse({"all_roles": roles}, status=status.HTTP_200_OK)

        except Exception as e:
            logging.error(e)
            return JsonResponse(
                {
                    "error": "Error occured while getting list of roles",
                    "error_i18n": "getRoleList",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class StaffRoleID(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get ids of system roles
        """
        try:

            # Create a system role <> id mapping
            system_role_id_map = {}
            system_role_objs = Group.objects.all()
            for role in system_role_objs:
                system_role_id_map[role.name] = role.id

            return JsonResponse(system_role_id_map, status=status.HTTP_200_OK)

        except Exception as e:
            logging.error(f"Error occured while getting system role ids: {e}")
            return JsonResponse(
                {
                    "error": f"Error occured while getting system role ids",
                    "error_i18n": "getRoleIds",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class StaffDisplayRole(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get all display roles of each system role
        """
        try:
            # Get data
            system_role_objs = Group.objects.all().exclude(name__in=MODGUT_ROLES)

            # Get all display roles
            display_roles = dict()
            for each_sys_role in system_role_objs:
                display_role_objs = display_role.objects.filter(
                    role=each_sys_role, partner=request.user.partner
                ).order_by("id")
                display_role_list = list(
                    map(
                        lambda d: {"name": d.name, "deletable": d.deletable},
                        display_role_objs,
                    )
                )
                display_roles[each_sys_role.name] = display_role_list

            return JsonResponse(display_roles, status=status.HTTP_200_OK)

        except Exception as e:
            logging.error(f"Error occured while getting display roles: {e}")
            return JsonResponse(
                {
                    "error": f"Error occured while getting display roles",
                    "error_i18n": "getDisplayRoles",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Add new display role to system role
        """
        try:
            # Get data
            system_role_name = request.data.get("system_role")
            display_role_name = request.data.get("display_role")
            system_role_obj = Group.objects.get(name=system_role_name)

            # Validate data
            if not system_role_obj or not display_role_name or not system_role_obj:
                raise CustomErrorAsDict(
                    {"error": "Invalid data", "error_i18n": "errror.invalidRoleData"}
                )

            # Check same as system role, or existing display role
            display_role_objs = display_role.objects.filter(
                name=display_role_name,
                partner=request.user.partner,
                role=system_role_obj,
            )
            if display_role_name == system_role_name or len(display_role_objs):
                raise CustomErrorAsDict(
                    {
                        "error": "Display role already exists",
                        "error_i18n": "displayRoleExist",
                    }
                )

            # Create new display role
            display_role_obj = display_role.objects.create(
                name=display_role_name,
                partner=request.user.partner,
                role=system_role_obj,
                deletable=True,
            )
            logging.info(
                f"user '{request.user}' was creating new a display role `{display_role_name}` for system role `{system_role_name}`."
            )
            return JsonResponse(
                {"display_role": display_role_obj.name}, status=status.HTTP_200_OK
            )

        except Group.DoesNotExist:
            logging.error(f"System role {system_role_name} does not exist")
            return JsonResponse(
                {
                    "error": f"System role {system_role_name} does not exist",
                    "error_i18n": "systemRoleNotExist",
                    "info": system_role_name,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except CustomErrorAsDict as e:
            logging.error(f"Cannot add new display role: {e.error}")
            return JsonResponse(
                {
                    "error": e.error,
                    "error_i18n": e.error_i18n,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Error occured while adding new display role: {e}")
            return JsonResponse(
                {
                    "error": f"Error occured while adding new display role",
                    "error_i18n": "addDisplayRole",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    def put(self, request):
        """
        Update display role
        """
        try:
            # Get data
            system_role_name = request.data.get("system_role")
            display_role_name = request.data.get("display_role")
            new_display_role_name = request.data.get("new_display_role")

            # Validate data
            if (
                not system_role_name
                or not display_role_name
                or not new_display_role_name
            ):
                raise CustomErrorAsDict(
                    {"error": "Invalid data", "error_i18n": "errror.invalidRoleData"}
                )

            # Check duplicate display role
            system_role_obj = Group.objects.get(name=system_role_name)
            display_role_objs = display_role.objects.filter(
                name=new_display_role_name,
                partner=request.user.partner,
                role=system_role_obj,
            )
            if len(display_role_objs):
                raise CustomErrorAsDict(
                    {
                        "error": "Display role already exists",
                        "error_i18n": "displayRoleExist",
                    }
                )

            # If there is no display role of this partner's system role, add new display role
            display_role_objs = display_role.objects.filter(
                partner=request.user.partner, role=system_role_obj
            )
            if not len(display_role_objs):
                # Otherwise, add new display role
                display_role_obj = display_role.objects.create(
                    name=new_display_role_name,
                    partner=request.user.partner,
                    role=system_role_obj,
                    deletable=True,
                )
                logging.info(
                    f"user '{request.user}' was creating a new display role `{new_display_role_name}` for system role `{system_role_name}``."
                )
                return JsonResponse({"message": "OK"}, status=status.HTTP_200_OK)

            # Update display role
            display_role_obj = display_role.objects.get(
                name=display_role_name,
                partner=request.user.partner,
                role=system_role_obj,
            )
            display_role_obj.name = new_display_role_name
            display_role_obj.save()
            logging.info(
                f"user '{request.user}' was editing a display role `{display_role_name}` to `{new_display_role_name}`."
            )
            return JsonResponse({"message": "OK"}, status=status.HTTP_200_OK)

        except Group.DoesNotExist:
            logging.error(f"System role {system_role_name} does not exist")
            return JsonResponse(
                {
                    "error": f"System role {system_role_name} does not exist",
                    "error_i18n": "systemRoleNotExist",
                    "info": system_role_name,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except display_role.DoesNotExist:
            logging.error(f"Display role {display_role_name} does not exist")
            return JsonResponse(
                {
                    "error": f"Display role {display_role_name} does not exist",
                    "error_i18n": "displayRoleNotExist",
                    "info": display_role_name,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except CustomErrorAsDict as e:
            logging.error(f"Cannot update display role: {e.error}")
            return JsonResponse(
                {
                    "error": e.error,
                    "error_i18n": e.error_i18n,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Error occured while updating display role: {e}")
            return JsonResponse(
                {
                    "error": f"Error occured while updating display role",
                    "error_i18n": "updateDisplayRole",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    def delete(self, request):
        """
        Delete display role
        """
        try:
            # Get data
            system_role_name = request.data.get("system_role")
            display_role_name = request.data.get("display_role")
            system_role_obj = Group.objects.get(name=system_role_name)

            # Check if any staff has this display role, if yes, cannot delete
            display_role_obj = display_role.objects.get(
                name=display_role_name,
                role=system_role_obj,
                partner=request.user.partner,
            )
            user_display_role_objs = user_display_role.objects.filter(
                display_role=display_role_obj
            )
            if len(user_display_role_objs):
                raise CustomErrorAsDict(
                    {
                        "error": "Cannot delete display role that has been assigned to some staffs",
                        "error_i18n": "cannotDeleteAssignedDisplayRole",
                    }
                )

            # Delete display role
            display_role_obj.delete()

            logging.info(
                f"user '{request.user}' was deleting a display role `{display_role_name}` from system role `{system_role_name}`."
            )
            return JsonResponse({"message": "OK"}, status=status.HTTP_200_OK)

        except Group.DoesNotExist:
            logging.error(f"System role {system_role_name} does not exist")
            return JsonResponse(
                {
                    "error": f"System role {system_role_name} does not exist",
                    "error_i18n": "systemRoleNotExist",
                    "info": system_role_name,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except display_role.DoesNotExist:
            logging.error(f"Display role {display_role_name} does not exist")
            return JsonResponse(
                {
                    "error": f"Display role {display_role_name} does not exist",
                    "error_i18n": "displayRoleNotExist",
                    "info": display_role_name,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except CustomErrorAsDict as e:
            logging.error(f"Cannot delete display role: {e.error}")
            return JsonResponse(
                {
                    "error": e.error,
                    "error_i18n": e.error_i18n,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Error occured while deleting display role: {e}")
            return JsonResponse(
                {
                    "error": f"Error occured while deleting display role",
                    "error_i18n": "deleteDisplayRole",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class StaffMaximumAccount(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get maximum number of staffs for each role
        """
        try:
            # Get specific partner and affiliate if requester is admin, otherwise get requester's affiliate
            affiliate_id = request.query_params.get("affiliate_id", None)
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            if request.user.belong_admin_unit:
                affiliate_obj = (
                    affiliate.objects.get(id=affiliate_id)
                    if affiliate_id
                    else request.user.affiliate
                )
            else:
                affiliate_obj = request.user.affiliate
            # Create dict for role's maximum accounts
            exclude_roles = S1_RESERVED_ROLES.copy()
            exclude_roles += (
                ADMIN_UNIT_ROLES if not request.user.belong_admin_unit else []
            )
            exclude_roles += AFFILIATE_ROLES if not affiliate_obj else []
            system_role_objs = Group.objects.all().exclude(name__in=exclude_roles)
            role_limits = {}
            role_availables = {}
            for each_sys_role in system_role_objs:
                role_limits[each_sys_role.name] = get_role_maximum_accounts(
                    each_sys_role.name, partner_obj, affiliate_obj
                )
                role_availables[each_sys_role.name] = get_role_maximum_accounts(
                    each_sys_role.name, partner_obj, affiliate_obj, True
                )
            # Sort roles by system_role priority
            role_limits = dict(
                sorted(
                    role_limits.items(),
                    key=lambda role: -SYSTEM_ROLES_PRIORITY.index(role[0]),
                )
            )

            return JsonResponse(
                {"role_limits": role_limits, "role_availables": role_availables},
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            logging.error(e)
            return JsonResponse(
                {
                    "error": "Error occured while getting role  maximum accounts",
                    "error_i18n": "getRoleMaximumAccounts",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
