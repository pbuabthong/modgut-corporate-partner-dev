from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from django.conf import settings
from partner.models import partner

import logging
logging = logging.getLogger(__name__)
class Partner(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            return JsonResponse({"name":partner_obj.name})
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting partner',
                'error_i18n': 'error.getPartner'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)