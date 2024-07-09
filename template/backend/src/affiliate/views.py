from django.conf import settings
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.forms.models import model_to_dict
from authentication.decorators import permission_required

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from app_utils.id import generate_id
from app_utils.error import CustomErrorAsDict, get_custom_error_dict
from app_utils.decorators import any_permission_required, restrict_partner_type
from app_utils.query_request import filter_by_parts, get_query_limit
from app_utils.notifications import notify_users
from affiliate.utils import MAX_DOCTOR, MAX_NURSE, MAX_SITE_ADMIN, get_site_admins
from app_utils.folder_banner import main as make_dir
from app_utils.send_email_partner import send_email_corp
from account.utils import (
    ADMIN_UNIT_ROLES,
    generate_username_from_email,
    get_display_roles,
    get_system_roles,
)

from affiliate.serializers import AffiliateSerializer

from affiliate.validations.affiliate import (
    validate_affiliate,
    validate_duplicate_in_list,
)

from account.models import User, display_role, user_display_role
from partner.models import partner
from affiliate.models import affiliate

import logging

logging = logging.getLogger(__name__)


class AffiliateList(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get list of affiliates
        """
        try:
            # Get a list of affiliates
            # * If requester belong to admin (belong_admin_unit) then get all affiliates,
            # * otherwise get only affiliates that requester belong to
            if request.user.belong_admin_unit:
                affiliates = affiliate.objects.filter(partner=settings.PARTNER_ID)
            else:
                affiliates = [request.user.affiliate]

            affiliate_id = request.query_params.get("affiliate_id", None)
            affiliates_data = AffiliateSerializer(affiliates, many=True).data
            affiliates_data = (
                list(filter(lambda a: a["id"] == int(affiliate_id), affiliates_data))
                if affiliate_id
                else affiliates_data
            )

            fields = ["id", "name_en", "name_th", "type", "f_type_th", "location", "primary_email", "is_active"]
            affiliates_data = filter_by_parts(affiliates_data, request, fields)
            affiliates_data = get_query_limit(affiliates_data, request)

            logging.info(
                f"user '{request.user}' was searching affiliate list and return {len(affiliates_data)} rows."
            )
            return JsonResponse(affiliates_data, safe=False)

        except Exception as e:
            logging.error(e)
            return JsonResponse(
                {
                    "error": "Error occured while getting list of affiliates",
                    "error_i18n": "getAffiliateList",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class Affiliate(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    @method_decorator(any_permission_required(["custom_view_affiliate", "custom_view_assigned_affiliate"]))
    def get(self, request):
        """
        Get affiliate info
        """
        try:
            affiliate_id = request.query_params.get("affiliate_id")
            
            # Get affiliate info
            # * If requester belong to admin (belong_admin_unit) then get all affiliates,
            # * otherwise get only affiliates that requester belong to
            if request.user.belong_admin_unit:
                affiliate_obj = affiliate.objects.get(id=affiliate_id)
            else:
                affiliate_obj = request.user.affiliate
            affiliate_info = AffiliateSerializer(affiliate_obj).data
            return JsonResponse(affiliate_info, status=status.HTTP_200_OK)
        except Exception as e:
            logging.error(e)
            return JsonResponse(
                {
                    "error": "Error occured while getting affiliate",
                    "error_i18n": "getAffiliate",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    @method_decorator(restrict_partner_type(is_group=True))
    @method_decorator(permission_required("create_affiliate"))
    def post(self, request):
        """
        Create new affiliate(s)
        """
        try:
            new_affiliates = request.data.get("affiliates")
            new_site_admins = request.data.get("site_admins")

            partner_obj = partner.objects.get(id=settings.PARTNER_ID)

            # Clone name_en to name_th if name_th is not provided
            for aff in new_affiliates:
                if not aff["name_th"]:
                    aff["name_th"] = aff["name_en"]

            # [VALIDATION] Validate each affiliate with incoming data
            validate_duplicate_in_list(new_affiliates)

            # [VALIDATION] Validate each affiliate with existing data
            for aff in new_affiliates:
                validate_affiliate(aff)

            # [VALIDATION] Validate new site admin(s) should not belong to admin unit
            exactly_new_site_admins = list(
                filter(lambda sa: sa["id"] == None, new_site_admins)
            )
            for staff in exactly_new_site_admins:
                if any(map(lambda r: r in ADMIN_UNIT_ROLES, get_system_roles(staff))):
                    raise CustomErrorAsDict(
                        {
                            "error": "Staff should not belong to admin unit.",
                            "error_i18n": "newStaffBelongAdminUnit",
                        }
                    )

            # [VALIDATION] Validate existing accounts by email for new staffs
            existing_emails = User.objects.filter(
                email__in=list(map(lambda s: s["email"], exactly_new_site_admins))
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

            # Create new affiliate(s) and site admin(s)
            affiliate_obj_list, new_site_admin_list = [], []
            to_notifies = [] # For notification, {name_en, name_th, staff_id}
            for index, aff in enumerate(new_affiliates):

                # * Create new affiliate
                new_affiliate_obj = affiliate.objects.create(
                    id=generate_id(f"{partner_obj.domain_slug.upper()}_A", affiliate),
                    name_en=aff["name_en"],
                    name_th=aff["name_th"],
                    location=aff["location"],
                    type=aff["type"],
                    primary_email=aff["primary_email"],
                    max_site_admin=MAX_SITE_ADMIN,
                    max_doctor=MAX_DOCTOR,
                    max_nurse=MAX_NURSE,
                    is_active=aff["is_active"],
                    partner=partner_obj,
                )
                affiliate_obj_list.append(new_affiliate_obj.id)

                # * Create new site admin
                staff = new_site_admins[index]

                display_role_objs = display_role.objects.filter(
                    partner=partner_obj, name__in=get_display_roles(staff)
                )

                # Check if staff is new or existing
                if staff["id"] == None:

                    # Generated & Formatted data
                    username = generate_username_from_email(staff["email"])
                    inter_call_code = staff["inter_call_code"] or None
                    account_mobile = staff["account_mobile"] or None
                    is_active = staff["is_active"]
                    belong_admin_unit = any(
                        map(lambda r: r in ADMIN_UNIT_ROLES, get_system_roles(staff))
                    )

                    new_site_admin_obj = User.objects.create(
                        id=generate_id(f"{partner_obj.domain_slug.upper()}_U", User),
                        first_name=staff["first_name"],
                        middle_name=staff["middle_name"],
                        last_name=staff["last_name"],
                        email=staff["email"],
                        inter_call_code=inter_call_code,
                        account_mobile=account_mobile,
                        affiliate=new_affiliate_obj,
                        partner=partner_obj,
                        username=username,
                        is_active=is_active,
                        belong_admin_unit=belong_admin_unit,
                    )
                    new_site_admin_obj.set_unusable_password()
                    new_site_admin_list.append(model_to_dict(new_site_admin_obj))

                    # Create new user_display_role relation
                    user_display_role_objs = []
                    for display_role_obj in display_role_objs:
                        user_display_role_objs.append(
                            user_display_role(
                                user=new_site_admin_obj, display_role=display_role_obj
                            )
                        )

                    # Save all created objects
                    new_site_admin_obj.save()
                    for user_display_role_obj in user_display_role_objs:
                        user_display_role_obj.save()

                    # Set to notify
                    to_notifies.append([new_site_admin_obj.id, new_affiliate_obj.name_en, new_affiliate_obj.name_th])

                else:

                    # Get existing staff
                    account_user_obj = User.objects.get(id=staff["id"])

                    # Update affiliate of the existing staff
                    account_user_obj.affiliate = new_affiliate_obj
                    account_user_obj.save()

                    # Manage display role
                    partner_obj = partner.objects.get(id=int(settings.PARTNER_ID))
                    old_display_role_objs = user_display_role.objects.filter(
                        user=account_user_obj
                    )
                    new_display_role_objs = display_role.objects.filter(
                        partner=partner_obj, name__in=get_display_roles(staff)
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

                    # Create new user_display_role relation if not exists
                    for display_role_obj in display_role_objs:
                        if not user_display_role.objects.filter(
                            user_id=staff["id"], display_role=display_role_obj
                        ).exists():
                            user_display_role.objects.create(
                                user_id=staff["id"], display_role_id=display_role_obj.id
                            )

                    # Set to notify
                    to_notifies.append([account_user_obj.id, new_affiliate_obj.name_en, new_affiliate_obj.name_th])

            # Create folder for affiliate
            make_dir(
                partner_domain_slug=partner_obj.domain_slug,
                affiliates=affiliate_obj_list,
            )

            # Send notification to each site admin of new affiliates if created by user who `belong_admin_unit` is True
            notified_affiliate = False
            if request.user.belong_admin_unit:
                for to_notify in to_notifies: # [staff_id, affiliate_name_en, affiliate_name_th]
                    notify_users(
                        request.user,
                        [to_notify[0]],
                        "G5-2B",
                        [request.user.partner.name_en, request.user.partner.name_th, to_notify[1], to_notify[2]],
                    )
                notified_affiliate = True

            # * BYPASS-ABLE FOR DEVELOPMENT
            if not settings.BYPASS_EXTERNAL_SERVICE:
                # prepare data
                new_affiliate_list = []
                for i, aff in enumerate(new_affiliates):
                    aff_dict = dict(
                        id=None,
                        partner=partner_obj.id,
                        affiliate_name=(
                            aff["name_en"]
                            if partner_obj.B1_email_notification_language == "english"
                            else aff["name_th"]
                        ),
                        email=aff["primary_email"],
                        site_admin_email=new_site_admin_list[i]['email'],
                    )
                    new_affiliate_list.append(aff_dict)

                # G5-2B: Send email when admin create new Affiliate
                send_email_corp(
                    mail_template_no        = 'G5-2B',
                    recipient_email_list    = new_affiliate_list,
                    pref_lang               = partner_obj.B1_email_notification_language,
                    sender_id               = request.user.id,
                    partner_name            = partner_obj.name_en if partner_obj.B1_email_notification_language == "english" else partner_obj.name_th,
                    partner_domain_slug     = partner_obj.domain_slug
                )

                # G1-1B: Send email when admin create new Affiliate and add new side admin
                if staff['id'] == None:
                    send_email_corp(
                        mail_template_no        = 'G1-1B',
                        recipient_email_list    = new_site_admin_list,
                        pref_lang               = partner_obj.B1_email_notification_language,
                        sender_id               = request.user.id,
                        partner_name            = partner_obj.name_en if partner_obj.B1_email_notification_language == "english" else partner_obj.name_th,
                        partner_domain_slug     = partner_obj.domain_slug
                    )
                notified_affiliate = True

            logging.info(
                f"user '{request.user}' was creating {len(new_affiliates)} new affiliate(s)."
            )
            return JsonResponse(
                {"new_aff_length": len(new_affiliates), "notified": notified_affiliate}
            )

        except CustomErrorAsDict as e:
            logging.error(f"Invalid affiliate info to create: {str(e.error)}")
            return JsonResponse(
                get_custom_error_dict(e),
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Cannot create new affiliate(s): {str(e)}")
            return JsonResponse(
                {
                    "error": "Error occured while creating new affliate(s)",
                    "error_i18n": "createAffliate",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    @method_decorator(restrict_partner_type(is_group=True))
    @method_decorator(permission_required("edit_affiliate"))
    def put(self, request):
        """
        Update affiliate info
        """
        try:
            data = {
                "id": request.data.get("id"),
                "name_en": request.data.get("name_en"),
                "name_th": request.data.get("name_th"),
                "location": request.data.get("location") or None,
                "type": request.data.get("type"),
                "primary_email": request.data.get("primary_email"),
                "is_active": request.data.get("is_active"),
            }

            # Clone name_en to name_th if name_th is not provided
            if not data["name_th"]:
                data["name_th"] = data["name_en"]

            # Validate incoming data
            validate_affiliate(data)

            # Update affiliate info
            affiliate_obj = affiliate.objects.get(id=data["id"])

            # Get previous name
            previous_name = (
                affiliate_obj.name_en
                if affiliate_obj.partner.B1_email_notification_language == "english"
                else affiliate_obj.name_th
            )

            affiliate_obj.name_en = data["name_en"]
            affiliate_obj.name_th = data["name_th"]
            affiliate_obj.location = data["location"]
            affiliate_obj.type = data["type"]
            affiliate_obj.primary_email = data["primary_email"]
            affiliate_obj.is_active = data["is_active"]
            affiliate_obj.save()

            # Try to send notification to each affiliate if edited by user who `belong_admin_unit` is True (FAILURE IGNORED)
            notified_affiliate = False
            try:
                if request.user.belong_admin_unit:
                    # Send notification to site admin
                    site_admin_objs = get_site_admins(affiliate_obj)
                    notify_users(
                        request.user,
                        site_admin_objs,
                        "G5-3B",
                        [request.user.partner.name_en, request.user.partner.name_th],
                    )
                    notified_affiliate = True

                # * BYPASS-ABLE FOR DEVELOPMENT
                if not settings.BYPASS_EXTERNAL_SERVICE:
                    # prepare data for G5-3B
                    affiliate_dict = model_to_dict(
                        affiliate_obj,
                        fields=["partner", "name_en", "name_th", "primary_email"],
                    )
                    affiliate_dict = dict(
                        id=None,
                        partner=affiliate_dict["partner"],
                        affiliate_name=previous_name,
                        email=affiliate_dict["primary_email"],
                    )

                    send_email_corp(
                        mail_template_no="G5-3B",
                        recipient_email_list=[affiliate_dict],
                        pref_lang=affiliate_obj.partner.B1_email_notification_language,
                        sender_id=request.user.id,
                        partner_name=(
                            affiliate_obj.partner.name_en
                            if affiliate_obj.partner.B1_email_notification_language
                            == "english"
                            else affiliate_obj.partner.name_th
                        ),
                        new_affiliate_name=(
                            data["name_en"]
                            if affiliate_obj.partner.B1_email_notification_language
                            == "english"
                            else data["name_th"]
                        ),
                        updated_at=affiliate_obj.updated_at.strftime("%d/%m/%Y %X"),
                    )
                    notified_affiliate = True

            except Exception as e:
                logging.error(f"Cannot send notification or email: {str(e)}")

            logging.info(
                f"user '{request.user}' was editing affiliate (id: {data['id']}) info ."
            )
            return JsonResponse({"notified": notified_affiliate})

        except ValueError as e:
            logging.error(f"Invalid account info to update: {str(e)}")
            return JsonResponse({"message": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        except affiliate.DoesNotExist:
            logging.error("Affiliate not found")
            return JsonResponse(
                {"error": "Affiliate not found", "error_i18n": "affliateNotFound"},
                status=status.HTTP_404_NOT_FOUND,
            )

        except CustomErrorAsDict as e:
            logging.error(f"Invalid affiliate info to update: {str(e.error)}")
            return JsonResponse(
                get_custom_error_dict(e),
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Cannot update account info: {str(e)}")
            return JsonResponse(
                {
                    "error": "Error occured while editing affliate.",
                    "error_i18n": "editAffliate",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class CurrentAffiliate(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get affiliate info of current user
        """
        try:
            affiliate_obj = request.user.affiliate

            if not affiliate_obj:
                return JsonResponse({}, status=status.HTTP_204_NO_CONTENT)

            affiliate_data = AffiliateSerializer(affiliate_obj).data
            return JsonResponse(affiliate_data, status=status.HTTP_200_OK)

        except Exception as e:
            logging.error(f"Cannot get affiliate info of current user: {e}")
            return JsonResponse(
                {
                    "error": "Error occured while getting current user's affiliate",
                    "error_i18n": "getAffiliate",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
