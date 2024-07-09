from django.conf import settings
from django.http import JsonResponse, HttpResponse, FileResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from qr_code.models import master_qr_table
from .utils import NOT_ALLOWED_BUSINESS_LIST
from partner.models import partner

from authentication.decorators import permission_required

from .serializers import PartnerPublicSerializer, PartnerSerializer

import os
import logging

logging = logging.getLogger(__name__)


class PartnerInfo(APIView):
    # ! This APIView is not protected by IsAuthenticated permission.
    # ! You need to check if the user is authenticated for the confidential information

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get information about the partner via partner id
        """
        try:
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            
            # Return all partner information if the user is authenticated
            if request.user and request.user.is_authenticated:
                return JsonResponse(
                    PartnerSerializer(partner_obj).data, status=status.HTTP_200_OK
                )
            
            # Return only public information if the user is not authenticated
            return JsonResponse(
                PartnerPublicSerializer(partner_obj).data, status=status.HTTP_200_OK
            )


        except partner.DoesNotExist:
            logging.error(f"Partner id:{settings.PARTNER_ID} does not exist")
            return JsonResponse(
                {
                    "error": "Partner does not exist",
                    "error_i18n": "partnerDoesNotExist",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as e:
            logging.error(f"Error while fetching partner information: {e}")
            return JsonResponse(
                {
                    "error": "Error while fetching partner information",
                    "error_i18n": "partnerFetchError",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class WebConfig(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get dynamic web configuration
        """
        try:
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            return JsonResponse(
                {
                    "C1_is_lifestyle_questionnaire_required": partner_obj.C1_is_lifestyle_questionnaire_required,
                    "C1_1_is_lifestyle_questionnaire_mandatory": partner_obj.C1_1_is_lifestyle_questionnaire_mandatory,
                }
            )

        except partner.DoesNotExist:
            logging.error(f"Partner id:{settings.PARTNER_ID} does not exist")
            return JsonResponse(
                {
                    "error": "Partner does not exist",
                    "error_i18n": "partnerDoesNotExist",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as e:
            logging.error(f"Error while fetching partner's web configuration: {e}")
            return JsonResponse(
                {
                    "error": "Error while fetching partner's web configuration",
                    "error_i18n": "webConfigFetchError",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @method_decorator(csrf_protect)
    @method_decorator(permission_required("edit_web_config"))
    def put(self, request):
        """
        Update dynamic web configuration
        """
        try:
            data = {
                "B1": request.data.get("B1_email_notification_language"),
                "B2_1": request.data.get("B2_1_noti_from_modgut_to_partner_email"),
                "B2": request.data.get("B2_noti_recipient_org"),
                "B2_2": request.data.get("B2_2_noti_from_modgut_to_partner_doctor"),
                "B4_1": request.data.get(
                    "B4_1_noti_from_affiliate_to_partner_required"
                ),
                "B4_2": request.data.get("B4_2_noti_from_affiliate_to_partner_email"),
            }

            partner_obj = partner.objects.get(id=settings.PARTNER_ID)

            partner_obj.B1_email_notification_language = data["B1"]

            if data["B2"] == "affiliate":
                partner_obj.B2_1_noti_from_modgut_to_partner_email = None
                partner_obj.B2_2_noti_from_modgut_to_partner_doctor = data["B2_2"]
            else:
                partner_obj.B2_1_noti_from_modgut_to_partner_email = data["B2_1"]
            partner_obj.B2_noti_recipient_org = data["B2"]

            if data["B4_1"] == False:
                partner_obj.B4_2_noti_from_affiliate_to_partner_email = None
            else:
                partner_obj.B4_2_noti_from_affiliate_to_partner_email = data["B4_2"]
            partner_obj.B4_1_noti_from_affiliate_to_partner_required = data["B4_1"]

            partner_obj.save()

            return JsonResponse({"message": "OK"}, status=status.HTTP_200_OK)

        except Exception as e:
            logging.error(f"Error while updating partner's web configuration: {e}")
            return JsonResponse(
                {
                    "error": "Error while updating partner's web configuration",
                    "error_i18n": "webConfigUpdateError",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class MasterCode(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            master_qr_table_obj = master_qr_table.objects.exclude(
                business__in=NOT_ALLOWED_BUSINESS_LIST
            )
            # master_qr_table_obj return a queryset
            res_dic = {}
            for mc in master_qr_table_obj:
                key = (mc.business, mc.distributor)
                if key not in res_dic:
                    res_dic[key] = {
                        "business": mc.business,
                        "distributor": mc.distributor,
                        "packages": [mc.package],
                    }
                else:
                    res_dic[key]["packages"].append(mc.package)
            master_code_list = list(res_dic.values())
            return JsonResponse(
                {"master_code": master_code_list}, status=status.HTTP_200_OK
            )

        except master_qr_table.DoesNotExist:
            logging.error(f"Master code does not exist")
            return JsonResponse(
                {
                    "error": "Master code does not exist",
                    "error_i18n": "masterCodeDoesNotExist",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as e:
            logging.error(f"Error while fetching master code: {e}")
            return JsonResponse(
                {
                    "error": "Error while fetching master code",
                    "error_i18n": "masterCodeFetchError",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class PartnerLogo(APIView):

    def get(self, request):
        """
        Get partner logo
        """
        try:
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)

            if not partner_obj.logo_image:
                logging.info(f"User request for partner logo but logo does not exist")
                return JsonResponse(
                    {
                        "error": "Partner logo does not exist",
                        "error_i18n": "partnerLogoDoesNotExist",
                    },
                    status=status.HTTP_404_NOT_FOUND,
                )

            # Get logo image
            if settings.DEBUG:
                # Serve file directly
                f = open(
                    os.path.join(
                        settings.BASE_DIR, "protected/", partner_obj.logo_image
                    ),
                    "rb",
                )

                logging.info(f"User request for partner logo")
                return FileResponse(f)

            # Tell NGINX to serve file
            response = HttpResponse()
            response["X-Accel-Redirect"] = f"/protected/{partner_obj.logo_image}"
            response["Content-Type"] = "image/png"
            
            logging.info(f"User request for partner logo")
            return response

        except partner.DoesNotExist:
            logging.error(f"Partner id:{settings.PARTNER_ID} does not exist")
            return JsonResponse(
                {
                    "error": "Partner does not exist",
                    "error_i18n": "partnerDoesNotExist",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as e:
            logging.error(f"Error while fetching partner's logo: {e}")
            return JsonResponse(
                {
                    "error": "Error while fetching partner's logo",
                    "error_i18n": "partnerLogoFetchError",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
