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

from .serializers import PartnerSerializer

import os
import logging
logging = logging.getLogger(__name__)

class PartnerInfo(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get information about the partner via partner id
        """
        try:
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            return JsonResponse(PartnerSerializer(partner_obj).data, status=status.HTTP_200_OK)
        
        except partner.DoesNotExist:
            logging.error(f'Partner id:{settings.PARTNER_ID} does not exist')
            return JsonResponse({
                'error': 'Partner does not exist',
                'error_i18n': 'partnerDoesNotExist'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            logging.error(f'Error while fetching partner information: {e}')
            return JsonResponse({
                'error': 'Error while fetching partner information',
                'error_i18n': 'partnerFetchError'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class WebConfig(APIView):

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get dynamic web configuration
        """
        try:
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            return JsonResponse({
                'C1_is_lifestyle_questionnaire_required': partner_obj.C1_is_lifestyle_questionnaire_required,
                'C1_1_is_lifestyle_questionnaire_mandatory': partner_obj.C1_1_is_lifestyle_questionnaire_mandatory
            })
        
        except partner.DoesNotExist:
            logging.error(f'Partner id:{settings.PARTNER_ID} does not exist')
            return JsonResponse({
                'error': 'Partner does not exist',
                'error_i18n': 'partnerDoesNotExist'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            logging.error(f'Error while fetching partner\'s web configuration: {e}')
            return JsonResponse({
                'error': 'Error while fetching partner\'s web configuration',
                'error_i18n': 'webConfigFetchError'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class MasterCode(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            master_qr_table_obj = master_qr_table.objects.exclude(business__in=NOT_ALLOWED_BUSINESS_LIST)
            # master_qr_table_obj return a queryset
            res_dic = {}
            for mc in master_qr_table_obj:
                key = (mc.business, mc.distributor)
                if key not in res_dic:
                    res_dic[key] = {"business": mc.business, "distributor": mc.distributor, "packages": [mc.package]}
                else:
                    res_dic[key]['packages'].append(mc.package)
            master_code_list = list(res_dic.values())
            return JsonResponse({"master_code": master_code_list}, status=status.HTTP_200_OK)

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
    
    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get partner logo
        """
        try:
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            
            # Get logo image
            if settings.DEBUG:
                # Serve file directly
                f = open(
                    os.path.join(settings.BASE_DIR, "protected/", partner_obj.logo_image), "rb"
                )
                return FileResponse(f)

            # Tell NGINX to serve file
            response = HttpResponse()
            response["X-Accel-Redirect"] = f"/protected/{partner_obj.logo_image}"
            response["Content-Type"] = "image/png"
            return response
        
        except partner.DoesNotExist:
            logging.error(f'Partner id:{settings.PARTNER_ID} does not exist')
            return JsonResponse({
                'error': 'Partner does not exist',
                'error_i18n': 'partnerDoesNotExist'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            logging.error(f'Error while fetching partner\'s logo: {e}')
            return JsonResponse({
                'error': 'Error while fetching partner\'s logo',
                'error_i18n': 'partnerLogoFetchError'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
