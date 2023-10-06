from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.middleware.csrf import get_token

from rest_framework import status
from rest_framework.views import APIView
from app_utils.helpers import get_visitor_ip_address

from django.contrib.auth import get_user_model, login, logout, authenticate

from account.models import login_tx

from app_utils.error import CustomError

import logging, re

User = get_user_model()
logging = logging.getLogger(__name__)

# Custom error
class DuplicateError(Exception): pass
class InvalidTokenError(Exception): pass
class TokenRequestNotFoundError(Exception): pass
class RequestOnCooldownError(Exception): pass
class TooManyRequestError(Exception): pass
class WrongCredential(Exception): pass

class CSRFToken(APIView):

    def get(self, request):
        return JsonResponse({ 'token': get_token(request) })

class LoginWithUsername(APIView):

    @method_decorator(csrf_protect)
    def post(self, request):
        identifier = request.data.get('identifier')
        password = request.data.get('password')
        try:
            if not identifier or not password:
                raise CustomError('Invalid authentication data')
            # Get account_user object based on identifier(Username, Email, Mobile)
            reg_mobile = re.compile(r'(^(0{1})+([0-9]{9})$)')
            if '@' in identifier:
                account_user_obj = get_object_or_404(User, email=identifier)
            elif len(identifier) == 10 and reg_mobile.search(identifier) != None:
                account_user_obj = get_object_or_404(User, account_mobile=identifier)
            else:
                account_user_obj = get_object_or_404(User, username=identifier)

            # Check if user is active
            user = authenticate(request, username=account_user_obj.username, password=password)
            if not user:
                raise WrongCredential('Wrong credential')
            # Login and log login_tx
            login(request, user)
            ip = get_visitor_ip_address(request)
            login_tx(account=user, ip=ip).save()
            logging.info(f'{identifier} login success.')
            return JsonResponse({
                'message': 'OK'
            }, status=status.HTTP_200_OK)

        except (CustomError, Http404, WrongCredential) as error:
            logging.info(f'{identifier} login failed: {str(error)}')

            if type(error) == Http404:
                response_status = status.HTTP_404_NOT_FOUND
                response_message = 'ชื่อบัญชีผู้ใช้หรือรหัสผ่านไม่ถูกต้อง'
                response_message_i18n = 'wrongCredential'
            elif type(error) == WrongCredential:
                response_status = status.HTTP_404_NOT_FOUND
                response_message = 'ชื่อบัญชีผู้ใช้หรือรหัสผ่านไม่ถูกต้อง'
                response_message_i18n = 'wrongCredential'
            else:
                response_status = status.HTTP_400_BAD_REQUEST
                response_message = str(error)
                response_message_i18n = 'error400'

            return JsonResponse({
                'error': response_message,
                'error_i18n': response_message_i18n
            }, status=response_status)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({
                'error': 'เกิดข้อผิดพลาด กรุณาลองใหม่ในภายหลัง',
                'error_i18n': 'error500'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class Logout(APIView):
    
    @method_decorator(csrf_protect)
    def get(self, request):
        logout(request)
        return redirect('/login')
    