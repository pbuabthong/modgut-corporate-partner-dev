from django.db.models import Q
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from user_account.models import customer
from user_profile.models import custom_user, address, account_setting
from affiliate.models import affiliate_customer

from user_account.serializers import UserAccountSerializer, UserInfoSerializer, ExistingUserSerializer

from app_utils.query_request import get_query_limit, filter_by_parts

from datetime import datetime

import pytz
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
        
    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Create new customer
        """

        """
        {'hn': '0000000000', 'nationality': 'Thai', 'identification_card_number': '1209701980057', 'title': 'Mr.',
        'first_name': 'ทัสนัย', 'middle_name': '', 'last_name': 'ศรีสวัสดิ์', 'dob': '2001-01-19T17:00:00.000Z', 'age_at_reg': 22, 'gender': 'male',
        'religion': 'not-specified', 'weight': 65, 'height': 173, 'bmi': 21.72, 'inter_call_code': 'Thailand +66', 'mobile': '0896948508',
        'have_underlying_disease': False, 'have_abnormality': False,
        
        'underlying_diseases': {'โรคตับแข็ง': False, 'โรคเบาหวาน': False, 'โรคซึมเศร้า': False, 'โรควิตกกังวล': False, 'โรคไบโพล่าร์': False, 'ภาวะไขมันพอกตับ': False,
        'โรคหลอดเลือดสมอง': False, 'ภาวะหลอดเลือดแข็ง': False, 'โรคลำไส้แปรปรวน (IBS)': False, 'ภาวะความดันโลหิตสูง': False, 'ภาวะไขมันในเลือดสูง': False,
        'โรคมะเร็งลำไส้ใหญ่ (CRC)': False, 'โรคแผลในกระเพาะอาหาร': False, 'โรคกระเพาะอาหารแปรปรวน (FD)': False, 'ภาวะหลอดเลือดมีลิ่มเลือด': False,
        'โรคลำไส้อักเสบเรื้อรัง (IBD)': False},
        
        'abnormalities': {'นอนกรน': False, 'ปวดหัว': False, 'ไมเกรน': False, 'ท้องผูก': False, 'ผื่นแพ้': False, 'ภูมิแพ้': False, 'ซึมเศร้า': False, 'ท้องเสีย': False,
        'กรดไหลย้อน': False, 'นอนหลับไม่สนิท': False, 'ท้องอืดท้องเฟ้อ': False, 'ปวดเมื่อยกล้ามเนื้อ': False, 'เหนื่อยและไม่มีแรงบ่อย ๆ': False},
        
        'other_underlying_diseases': None, 'other_abnormalities': None, 'have_other_underlying_diseases': False, 'have_other_abnomalities': False}
        """

        # Prepare incoming data
        hn = request.data.get('hn')
        nationality = request.data.get('nationality')
        identification_card_number = request.data.get('identification_card_number')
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
        username = hn
        dob = pytz.utc.localize(datetime.strptime(dob, '%Y-%m-%dT%H:%M:%S.%fZ'))

        # Check existing HN, if exist then return error, otherwise create new customer
        try:
            affiliate_customer.objects.get(affiliate=request.user.affiliate_id, hn=hn)
            return JsonResponse({
                'error': 'HN already exist',
                'error_i18n': 'error.hnAlreadyExist'
            }, status=status.HTTP_400_BAD_REQUEST)
        except affiliate_customer.DoesNotExist:
            # Create new d3:account_user
            customer_account_user = customer(
                username=username,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                date_joined=datetime.now(),
                system_created_acc='partner',
            )
            # TODO: Create new d3:custom_user
            customer_custom_user = custom_user(
                role_id_id=1,
                user_id=customer_account_user,
                nationality=nationality,
                identification_card_number=identification_card_number,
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
            customer_obj = UserInfoSerializer(customer_obj)
            return JsonResponse(customer_obj.data, safe=False)
