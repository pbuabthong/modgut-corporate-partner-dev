from django.db.models import Q
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from authentication.decorators import permission_required
from django.utils.timezone import make_aware

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from user_account.models import customer
from user_profile.models import custom_user, address, account_setting
from affiliate.models import affiliate_customer
from mykits.models import lab_test

from user_account.serializers import AffiliateCustomerDetailedSerializer, UserInfoSerializer, ExistingUserSerializer

from app_utils.error import ValidationError, make_i18n_keyword
from app_utils.query_request import filter_by_parts_single, get_limit
from account.utils import is_only_doctor
from .utils import update_customer_data
from .validators import validate_customer_data

from datetime import datetime

import pytz
import logging
logging = logging.getLogger(__name__)

class UserList(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get list of customers
        """
        try:
            # Get a list of customers under current user's affiliate
            # * If requester belong to admin (belong_admin_unit) then get all customers,
            # * otherwise get customers under requester's affiliate
            if request.user.belong_admin_unit:
                affiliate_customer_objs = affiliate_customer.objects.filter(affiliate__partner=request.user.partner_id)
            else:
                affiliate_customer_objs = affiliate_customer.objects.filter(affiliate=request.user.affiliate_id)

            # Filter by specific affiliate id
            affiliate_id = request.GET.get('affiliate_id')
            if affiliate_id:
                affiliate_customer_objs = affiliate_customer_objs.filter(affiliate_id=affiliate_id)

            # Filter by customer in-care for user with doctor role only
            if is_only_doctor(request.user):
                customer_ids = list(set(list(lab_test.objects.filter(doctor_partner_id=request.user.id).values_list('custom_user__user_id_id', flat=True))))
                affiliate_customer_objs = affiliate_customer_objs.filter(customer_id__in=customer_ids)
                
            #################################
            # Serialize data
            #################################

            # Batch the customer queries
            affiliate_customer_ids = list(affiliate_customer_objs.values_list('customer_id', flat=True))
            customer_objs = customer.objects.filter(id__in=affiliate_customer_ids)
            customers = {obj.id: obj for obj in customer_objs}

            # Serialize data and filter serialized data by search query and limit
            data_fields = ['hn', 'first_name', 'middle_name', 'last_name']
            limit = get_limit(request)
            affiliate_customer_serialized_data = []
            for affiliate_customer_obj in affiliate_customer_objs:
                data = AffiliateCustomerDetailedSerializer(
                    affiliate_customer_obj,
                    context={
                        'customers': customers
                    }
                ).data
                # Filter by search query
                if filter_by_parts_single(data, request, data_fields):
                    affiliate_customer_serialized_data.append(data)
                # Check if the serialized data is already enough
                if limit != -1 and len(affiliate_customer_serialized_data) >= limit:
                    break

            logging.info(f"user '{request.user}' was searching customer list and return {len(affiliate_customer_serialized_data)} rows.")
            return JsonResponse(affiliate_customer_serialized_data, safe=False)
        
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of customers',
                'error_i18n': 'getCustomerList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
class ExistingUser(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    @method_decorator(permission_required('create_customer'))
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
        
        related_customers = ExistingUserSerializer(related_customers, many=True, context={'request': request})

        logging.info(f"user '{request.user}' was searching existing users those match identification_card_number or first_name and last_name.")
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
                'error_i18n': 'missingCustomerId'
            }, status=status.HTTP_400_BAD_REQUEST)
        try:
            customer_obj = customer.objects.get(id=id)
            customer_obj = UserInfoSerializer(customer_obj, context={'request': request})
            logging.info(f"user '{request.user}' was searching customer(id: {id}) information.")
            return JsonResponse(customer_obj.data, safe=False)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting customer information',
                'error_i18n': make_i18n_keyword(str(e))
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    @method_decorator(csrf_protect)
    @method_decorator(permission_required('create_customer'))
    def post(self, request):
        """
        Create new customer
        """

        # Prepare incoming data
        hn = request.data.get('hn')
        nationality = request.data.get('nationality')
        identification_card_number = request.data.get('identification_card_number')
        pref_lang = request.data.get('pref_lang')
        notify_lang = request.data.get('notify_lang')
        title = request.data.get('title')
        first_name = request.data.get('first_name')
        middle_name = request.data.get('middle_name')
        last_name = request.data.get('last_name')
        dob = request.data.get('dob')
        age_at_reg = request.data.get('age_at_reg')
        gender = request.data.get('gender')
        religion = request.data.get('religion')
        weight = request.data.get('weight')
        height = request.data.get('height')
        bmi = request.data.get('bmi')
        inter_call_code = request.data.get('inter_call_code')
        mobile = request.data.get('mobile')
        have_underlying_disease = request.data.get('have_underlying_disease')
        have_abnormality = request.data.get('have_abnormality')
        underlying_diseases = request.data.get('underlying_diseases')
        abnormalities = request.data.get('abnormalities')
        other_underlying_diseases = request.data.get('other_underlying_diseases')
        other_abnormalities = request.data.get('other_abnormalities')

        # Format / Calculate data
        username = f'{request.user.partner.domain_slug}_{hn}'
        # Try to convert full datetime string to date, otherwise convert date string to date
        try:
            dob = pytz.utc.localize(datetime.strptime(dob, '%Y-%m-%dT%H:%M:%S.%fZ')).date()
        except:
            dob = pytz.utc.localize(datetime.strptime(dob, '%Y-%m-%d')).date()

        try:
            # Validate incoming data
            validate_customer_data(data=request.data, affiliate_id=request.user.affiliate_id)
        
            # Create new d3:account_user
            customer_account_user = customer(
                username=username,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                date_joined=make_aware(datetime.now()),
                system_created_acc='partner',
            )
            
            # Create new d3:custom_user
            customer_custom_user = custom_user(
                role_id_id=1,
                user_id=customer_account_user,
                nationality=nationality,
                identification_card_number=identification_card_number,
                pref_lang=pref_lang,
                notify_lang=notify_lang,
                title=title,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                dob=dob,
                age_at_reg=age_at_reg,
                gender=gender,
                religion=religion,
                weight=weight,
                height=height,
                bmi=bmi,
                inter_call_code=inter_call_code,
                mobile=mobile,
                # Health Data
                have_underlying_disease=have_underlying_disease,
                have_abnormality=have_abnormality,
                underlying_diseases=underlying_diseases,
                abnormalities=abnormalities,
                other_underlying_diseases=other_underlying_diseases,
                other_abnormalities=other_abnormalities,
            )

            # Create new empty d3:address & d3:account_setting
            customer_address = address(custom_user_id=customer_custom_user)
            customer_account_setting = account_setting(account_user=customer_account_user)

            # Save all data
            customer_account_user.save()
            customer_custom_user.save()
            customer_address.save()
            customer_account_setting.save()

            # Create new d3:affiliate_customer
            affiliate_customer.objects.create(
                hn=hn,
                customer_id=customer_account_user.id,
                affiliate_id=request.user.affiliate_id,
            )

            # Return new customer information
            customer_obj = customer.objects.get(id=customer_account_user.id)
            customer_obj = UserInfoSerializer(customer_obj, context={'request': request})
            logging.info(f"user '{request.user}' was creating new customer (id: {customer_account_user.id}).")
            return JsonResponse(customer_obj.data, safe=False)
        
        except ValidationError as e:
            logging.error(e)
            return JsonResponse({
                'error': str(e),
                'error_i18n': make_i18n_keyword(str(e))
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while creating new customer',
                'error_i18n': 'createCustomer'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    @method_decorator(csrf_protect)
    @method_decorator(permission_required('edit_customer'))
    def put(self, request):
        """
        Update customer information
        """
        # Getting customer id to update
        id = request.data.get('id')
        if not id:
            return JsonResponse({
                'error': 'Missing customer id',
                'error_i18n': 'missingCustomerId'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Validate and update customer data
        try:
            validate_customer_data(data=request.data, affiliate_id=request.user.affiliate_id)
            update_customer_data(id=id, data=request.data)
            logging.info(f"user '{request.user}' was updating customer(id: {id}) information.")
        
        except ValidationError as e:
            logging.error(e)
            return JsonResponse({
                'error': str(e),
                'error_i18n': make_i18n_keyword(str(e))
            }, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting customer information',
                'error_i18n': 'getCustomerInfo'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class UserAffiliates(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get customer affiliates information by id
        """
        id = request.GET.get('id')
        if not id:
            return JsonResponse({
                'error': 'Missing customer id',
                'error_i18n': 'missingCustomerId'
            }, status=status.HTTP_400_BAD_REQUEST)
        try:
            affiliate_customer_objs = affiliate_customer.objects.filter(customer_id=id)
            affiliate_customer_serialized_data = []
            customer_objs = customer.objects.filter(id=id)
            customers = {obj.id: obj for obj in customer_objs}
            for affiliate_customer_obj in affiliate_customer_objs:
                data = AffiliateCustomerDetailedSerializer(
                    affiliate_customer_obj,
                    context={
                        'customers': customers
                    }
                ).data
                affiliate_customer_serialized_data.append(data)
            logging.info(f"user '{request.user}' was searching customer affiliates of customer (id: {id}) information.")
            return JsonResponse(affiliate_customer_serialized_data, safe=False)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting customer information',
                'error_i18n': make_i18n_keyword(str(e))
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)