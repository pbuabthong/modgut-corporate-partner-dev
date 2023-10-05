from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth import get_user_model
from django.conf import settings
from django.contrib.auth.models import Group

from account.validations.account import validate_account_info

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from account.serializers import AccountSerializer

from app_utils.query_request import filter_by_parts, get_query_limit

from affiliate.models import affiliate
from account.models import display_role
from partner.models import partner

import logging

User = get_user_model()
logging = logging.getLogger(__name__)

class AccountInfo(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            staff_id = request.query_params.get('staff_id')
            staff_obj = User.objects.get(id=staff_id)
            return JsonResponse({
                'first_name': staff_obj.first_name, 
                'middle_name': staff_obj.middle_name,
                'last_name': staff_obj.last_name,
                'role': str(staff_obj.role),
                'affiliate': {
                    'name': staff_obj.affiliate.name,
                    'location': staff_obj.affiliate.location,
                },
                'email': staff_obj.email,
                'mobile': staff_obj.account_mobile,
            })
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting account info of staff',
                'error_i18n': 'error.getStaffInfo'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @method_decorator(csrf_protect)
    def post(self, request):
        try:
            query_parameters = request.GET
            # Iterate through the query parameters and collect values
            new_staff_list = []
            for key, value in query_parameters.items():
                if key.startswith('newAccountsList[') and key.endswith('][id]'):
                    # Extract the 'id' value from the query parameter
                    id = value
                    first_name_key = key.replace('][id]', '][first_name]')
                    last_name_key = key.replace('][id]', '][last_name]')
                    middle_name_key = key.replace('][id]', '][middle_name]')
                    email_key = key.replace('][id]', '][email]')
                    mobile_key = key.replace('][id]', '][mobile]')
                    affiliate_key = key.replace('][id]', '][affiliate]')
                    role_key = key.replace('][id]', '][role]')

                    first_name_value = query_parameters.get(first_name_key)
                    last_name_value = query_parameters.get(last_name_key)
                    middle_name_value = query_parameters.get(middle_name_key)
                    email_value = query_parameters.get(email_key)
                    mobile_value = query_parameters.get(mobile_key)
                    affiliate_value = query_parameters.get(affiliate_key)
                    role_value = query_parameters.get(role_key)

                    new_staff_list.append({
                        'id': id,
                        'first_name': first_name_value,
                        'last_name': last_name_value,
                        'middle_name': middle_name_value,
                        'email': email_value,
                        'mobile': mobile_value,
                        'affiliate': affiliate_value,
                        'role': role_value,
                    })
            for staff in new_staff_list:
                User.objects.create(first_name=staff['first_name'], middle_name=staff['middle_name'], last_name=staff['last_name'],
                                    email=staff['email'], account_mobile=staff['mobile'], affiliate=affiliate.objects.get(name=staff['affiliate']),
                                    role=Group.objects.get(name=staff['role']), display_role=display_role.objects.get(role=Group.objects.get(name=staff['role'])),
                                    partner=partner.objects.get(id=settings.PARTNER_ID), username='gen_user' + str(User.objects.count() + 1)
                                    )
            return JsonResponse({
                'new_staff_length': len(new_staff_list)
            })
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting account info of staff',
                'error_i18n': 'error.getStaffInfo'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @method_decorator(csrf_protect)
    def put(self, request):
        # Get data
        staff_id = request.query_params.get('staff_id')
        first_name = request.query_params.get('first_name')
        middle_name = request.query_params.get('middle_name')
        last_name = request.query_params.get('last_name')
        email = request.query_params.get('email')
        mobile = request.query_params.get('mobile')
        aff = request.query_params.get('affiliate')
        role = request.query_params.get('role')
        location = request.query_params.get('location')
        try:
            # Validate data
            # TODO: Uncomment when login is implemented
            # if int(staff_id) != request.user.id:
            #     return JsonResponse({'message': 'You do not have permission to do this action.'}, status=status.HTTP_403_FORBIDDEN)
            update_col = {'first_name':first_name, 'middle_name':middle_name, 'last_name':last_name, 'email':email, 'mobile':mobile,
                    'affiliate':aff, 'role':role, 'location':location
                    }
            validate_account_info(update_col)
            # TODO: Uncomment when implement
            # Update data in database
            account_user_obj = User.objects.get(id=int(staff_id))
            account_user_obj.first_name = first_name
            account_user_obj.middle_name = middle_name
            account_user_obj.last_name = last_name
            account_user_obj.email = email
            account_user_obj.account_mobile = mobile
            account_user_obj.affiliate = affiliate.objects.get(name=aff)
            account_user_obj.role = Group.objects.get(name=role)
            account_user_obj.save()
            return JsonResponse({'message': 'แก้ไขข้อมูลเรียบร้อยแล้ว'}, status=status.HTTP_200_OK)
        except ValueError as e:
            logging.error(f'Invalid account info to update: {str(e)}')
            return JsonResponse({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            logging.error(f'Cannot update account info: {str(e)}')
            return JsonResponse({'message': 'ไม่สามารถแก้ไขข้อมูลได้ กรุณาติดต่อผู้ดูแลระบบ'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class CurrentAccountInfo(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        return JsonResponse({
            'id': request.user.id,
            'username': request.user.username,
            'first_name': request.user.first_name,
            'middle_name': request.user.middle_name,
            'last_name': request.user.last_name,
            'system_role': request.user.role.name,
            'display_role': request.user.display_role.name,
            'partner_id': request.user.affiliate.partner.id,
            'affiliate_id': request.user.affiliate.id
        }, status=status.HTTP_200_OK)

class StaffList(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            staffs = User.objects.all()
            staffs = AccountSerializer(staffs, many=True)
            fields = ['affiliate']
            staffs = filter_by_parts(staffs.data, request, fields)
            staffs = get_query_limit(staffs, request)
            # Filter by query params: role_id, affiliate
            affiliate_id = request.query_params.get('affiliate_id', None)
            role_id = request.query_params.get('role_id', None)
            role_str = Group.objects.get(id=role_id).name if role_id else None
            staffs = list(filter(lambda staff: staff['affiliate'] == affiliate_id, staffs)) if affiliate_id else staffs
            staffs = list(filter(lambda staff: staff['role'] == role_str, staffs)) if role_str else staffs
            return JsonResponse(staffs, safe=False)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of staffs',
                'error_i18n': 'error.getStaffList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class StaffRole(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        try:
            partner_obj = partner.objects.get(id=int(settings.PARTNER_ID))
            display_role_obj = display_role.objects.filter(partner=partner_obj)
            
            return JsonResponse({
            'all_roles': [ {'display_role': str(each_dis_role.name),
                           'system_role': str(each_dis_role.role.name)} for each_dis_role in display_role_obj]
        }, status=status.HTTP_200_OK)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of roles',
                'error_i18n': 'error.getRoleList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    