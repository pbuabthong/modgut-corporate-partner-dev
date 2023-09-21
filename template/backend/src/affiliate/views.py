from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from affiliate.serializers import AffiliateSerializer
from app_utils.query_request import filter_by_parts, get_query_limit
from affiliate.models import affiliate
import logging
class AffiliateList(APIView):
    # TODO: Uncomment when login is implemented
    # permission_classes = [IsAuthenticated]
    # TODO: Uncomment when login is implemented
    # @method_decorator(csrf_protect)
    def get(self, request):
        try:
            affiliates = affiliate.objects.all()
            affiliates = AffiliateSerializer(affiliates, many=True)
            fields = ['name', 'location']
            affiliates = filter_by_parts(affiliates.data, request, fields)
            return JsonResponse(affiliates, safe=False)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of staffs',
                'error_i18n': 'error.getStaffList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)