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
from app_utils.decorators import restrict_partner_type
from app_utils.query_request import filter_by_parts, get_query_limit
from app_utils.notifications import notify_users
from affiliate.utils import get_site_admins
from app_utils.folder_banner import main as make_dir
from app_utils.send_email_partner import send_email_corp

from affiliate.serializers import AffiliateSerializer

from affiliate.validations.affiliate import (
    validate_affiliate,
    validate_duplicate_in_list,
)

from partner.models import partner
from affiliate.models import affiliate

import logging

logging = logging.getLogger(__name__)


class AffiliateList(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    @method_decorator(restrict_partner_type(is_group=True))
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

            # Filter by search query and limit
            fields = ["id", "name", "location", "primary_email"]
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
    @method_decorator(permission_required("custom_view_affiliate"))
    def get(self, request):
        """
        Get affiliate info
        """
        try:
            affiliate_id = request.query_params.get("affiliate_id")
            affiliate_obj = affiliate.objects.get(id=affiliate_id)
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

            # TODO: Getting affiliate config (max_site_admin, max_doctor, max_nurse)
            max_site_admin = 1
            max_doctor = 5
            max_nurse = 10

            partner_obj = partner.objects.get(id=settings.PARTNER_ID)

            # Clone name_en to name_th if name_th is not provided
            for afl in new_affiliates:
                if not afl["name_th"]:
                    afl["name_th"] = afl["name_en"]

            # Validate each affiliate with incoming data
            validate_duplicate_in_list(new_affiliates)

            # Validate each affiliate with existing data
            for afl in new_affiliates:
                validate_affiliate(afl)

            # Create new affiliate
            affiliate_obj_list = []
            for afl in new_affiliates:
                new_affiliate_obj = affiliate.objects.create(
                    id=generate_id(partner_obj.domain_slug.upper(), affiliate),
                    name_en=afl["name_en"],
                    name_th=afl["name_th"],
                    location=afl["location"],
                    type=afl["type"],
                    primary_email=afl["primary_email"],
                    max_site_admin=max_site_admin,
                    max_doctor=max_doctor,
                    max_nurse=max_nurse,
                    is_active=afl["is_active"],
                    partner=partner_obj,
                )
                affiliate_obj_list.append(new_affiliate_obj.id)

            # Create folder for affiliate
            make_dir(partner_domain_slug=partner_obj.domain_slug, affiliates=affiliate_obj_list)

            # Send notification to each new affiliate if created by user who `belong_admin_unit` is True
            notified_affiliate = False
            if request.user.belong_admin_unit:
                # TODO: Send notification to each new affiliate
                notified_affiliate = True
            
            # * BYPASS-ABLE FOR DEVELOPMENT
            if not settings.BYPASS_EXTERNAL_SERVICE:
                # prepare data
                new_affiliate_list = []
                for aff in new_affiliates:
                    aff_dict = dict(
                        id = None, 
                        partner = partner_obj.id,
                        affiliate_name = aff['name_en'] if partner_obj.B1_email_notification_language == "english" else aff['name_th'],
                        email = aff['primary_email'],
                        site_admin_email = None, 
                    )
                    new_affiliate_list.append(aff_dict)

                send_email_corp(
                    mail_template_no        = 'G5-2B',
                    recipient_email_list    = new_affiliate_list,
                    pref_lang               = partner_obj.B1_email_notification_language,
                    sender_id               = request.user.id,
                    partner_name            = partner_obj.name_en if partner_obj.B1_email_notification_language == "english" else partner_obj.name_th,
                    partner_domain_slug     = partner_obj.domain_slug
                )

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
            previous_name = affiliate_obj.name_en if affiliate_obj.partner.B1_email_notification_language == "english" else affiliate_obj.name_th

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
                    # TODO: Send email
                    notified_affiliate = True
                
                # * BYPASS-ABLE FOR DEVELOPMENT
                if not settings.BYPASS_EXTERNAL_SERVICE:
                    # prepare data for G5-3B
                    affiliate_dict = model_to_dict(affiliate_obj, fields=["partner", "name_en", "name_th", "primary_email"])
                    affiliate_dict = dict(id=None, partner=affiliate_dict['partner'], affiliate_name=previous_name, email=affiliate_dict['primary_email'])

                    send_email_corp(
                        mail_template_no        = 'G5-3B',
                        recipient_email_list    = [affiliate_dict],
                        pref_lang               = affiliate_obj.partner.B1_email_notification_language,
                        sender_id               = request.user.id,
                        partner_name            = affiliate_obj.partner.name_en if affiliate_obj.partner.B1_email_notification_language == "english" else affiliate_obj.partner.name_th,
                        new_affiliate_name      = data["name_en"] if affiliate_obj.partner.B1_email_notification_language == "english" else data["name_th"],
                        updated_at              = affiliate_obj.updated_at.strftime("%d/%m/%Y %X")
                    )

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
