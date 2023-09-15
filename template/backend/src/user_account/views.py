from django.db.models import Q
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from app_utils.query_request import get_query_limit, filter_by_parts
from user_account.models import customer

from user_account.serializers import UserAccountSerializer

import logging

class UserList(APIView):
    # TODO: Uncomment when login is implemented
    # permission_classes = [IsAuthenticated]
    # TODO: Uncomment when login is implemented
    # @method_decorator(csrf_protect)
    def get(self, request):
        try:
            # Get all customers that is not minor and have some identifier field
            customers = customer.objects.all()
            customers = UserAccountSerializer(customers, many=True)
            fields = ['first_name', 'middle_name', 'last_name', 'affiliate']
            customers = filter_by_parts(customers.data, request, fields)
            # Get query limit
            customers = get_query_limit(customers, request)
            return JsonResponse(customers, safe=False)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of customers',
                'error_i18n': 'error.getCustomerList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
