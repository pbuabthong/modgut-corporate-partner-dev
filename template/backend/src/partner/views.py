from django.conf import settings
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from partner.models import partner

from .serializers import PartnerSerializer

import logging
logging = logging.getLogger(__name__)

class PartnerInfo(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get information about the partner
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
                'C2_is_lifestyle_questionnaire_mandatory': partner_obj.C2_is_lifestyle_questionnaire_mandatory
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