from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from partner.models import partner
import logging
class Partner(APIView):
    # TODO: Uncomment when login is implemented
    # permission_classes = [IsAuthenticated]
    # TODO: Uncomment when login is implemented
    # @method_decorator(csrf_protect)
    def get(self, request):
        try:
            partner_id = request.query_params.get('partner_id')
            partner_obj = partner.objects.get(id=partner_id)
            return JsonResponse({"name":partner_obj.name})
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting partner',
                'error_i18n': 'error.getPartner'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)