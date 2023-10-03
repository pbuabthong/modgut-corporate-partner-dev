from django.db.models import Q
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from user_account.models import customer
from affiliate.models import affiliate_customer

from app_utils.query_request import get_query_limit, filter_by_parts

from user_account.serializers import UserAccountSerializer, UserInfoSerializer, ExistingUserSerializer

import logging

class UserList(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            # Get a list of customers under current user's affiliate
            # * If requester belong to admin (belong_admin_unit) then get all customers,
            # * otherwise get customers under requester's affiliate
            if request.user.belong_admin_unit:
                affiliate_customer_ids = affiliate_customer.objects.filter(affiliate=request.user.affiliate_id)
            else:
                affiliate_customer_ids = affiliate_customer.objects.filter(affiliate__partner=request.user.partner_id)
            affiliate_customer_ids = list(affiliate_customer_ids.values_list('customer_id', flat=True))
            customers = customer.objects.filter(id__in=affiliate_customer_ids)
            customers = UserAccountSerializer(customers, many=True, context={'affiliate_id': request.user.affiliate_id})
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
        
class ExistingUser(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Get any users those match identification_card_number or first_name and last_name
        """
        identification_card_number = request.data.get('identification_card_number')
        first_name = request.data.get('first_name')
        last_name = request.data.get('last_name')
        # Get all customers that is not minor and have some identifier field
        related_customers = customer.objects.filter((
            # Matched by first_name and last_name
            ((~Q(first_name='') & ~Q(first_name=None) & Q(first_name=first_name)) & 
             (~Q(last_name='') & ~Q(last_name=None) & Q(last_name=last_name))) |
            # Matched by identification_card_number
            (~Q(custom_user__identification_card_number='') & Q(custom_user__identification_card_number=identification_card_number))
        ) & Q(parent_id=None)).distinct()
        related_customers = ExistingUserSerializer(related_customers, many=True)
        return JsonResponse(related_customers.data, safe=False)
    
class User(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get customer information by id
        """
        id = request.GET.get('id')
        if not id:
            return JsonResponse({
                'error': 'Missing customer id',
                'error_i18n': 'error.missingId'
            }, status=status.HTTP_400_BAD_REQUEST)
        try:
            customer_obj = customer.objects.get(id=id)
            customer_obj = UserInfoSerializer(customer_obj)
            return JsonResponse(customer_obj.data, safe=False)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting customer information',
                'error_i18n': 'error.getCustomerInfo'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)