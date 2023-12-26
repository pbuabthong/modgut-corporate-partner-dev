from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.http.response import FileResponse, HttpResponse
from django.conf import settings
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str
from django.contrib.auth import get_user_model

from django_redis import get_redis_connection

from account.serializers import AccountSerializer
from user_account.serializers import UserInfoSerializer

from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response

from app_utils.encode import hash_route_to_view_pdf_consent
from app_utils.create_url_for_account import generate_url_consent_slug
from app_utils.encrypt_pdf import encrypt_pdf
from consents.utils import consent as cs
from authentication.utils import generate_token_from_uid
from account.utils import generate_token

from user_profile.models import custom_user
from user_account.models import customer
from consents.models import consent
from affiliate.models import affiliate_customer

from datetime import date, datetime
import json
import os, random, logging

User = get_user_model()

logging = logging.getLogger(__name__)

PROJECT_DIR = settings.BASE_DIR
LIST_PROTECTED_PDF_PWD = settings.LIST_PROTECTED_PDF_PWD

class ConsentRequest(APIView):

    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Handle consent request from nurse and send a link to customer.
        """
        try:
            # Check if customer exist
            cid = request.data.get('cid')
            affiliate_customer.objects.get(customer_id=cid, affiliate=request.user.affiliate)
            customer_obj = customer.objects.get(pk=cid)

            # Check if customer has active consent
            has_active_consent = consent.objects.filter(user=customer_obj, status='active').exists()
            if has_active_consent:
                logging.info(f'Customer (id:{cid}) already has active consent.')
                return JsonResponse({
                    'error': 'Customer already has active consent.',
                    'error_i18n': 'alreadyHasActiveConsent'
                }, status=status.HTTP_400_BAD_REQUEST)

            # TODO: Send consent request to customer
            destination = request.data.get('destination')
            channel = request.data.get('channel')

            # Create token for nurse
            token = generate_token_from_uid(request.user.id)
            logging.info(f'Nurse {request.user} is requesting consent to customer (id:{cid}) on {channel} ({destination}).')
            return JsonResponse({ 'token': token })
        
        except (customer.DoesNotExist, affiliate_customer.DoesNotExist):
            logging.error(f'Customer (id:{cid}) does not exist.')
            return JsonResponse({
                'error': 'Customer does not exist.',
                'error_i18n': 'customerDoesNotExist'
            }, status=status.HTTP_404_NOT_FOUND)

        except Exception as error:
            logging.error(f'Error at consent request: {error}')
            return JsonResponse({
                'error': 'Internal server error.',
                'error_i18n': 'error500'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
class ConsentResponse(APIView):

    @method_decorator(csrf_protect)
    def post(self, request):
        """
        Handle customer response to consent and notify to nurse.
        """
        token = request.data.get('token')
        connection = get_redis_connection('default')
        data = json.dumps({'id': 1, 'token': token}) # TODO: Replace hardcode id
        connection.publish('notify_consent_responsed', data)
        connection.close()
        return Response('OK')

def decrypt_customer_info(request, uidb64, token, contact, consent_type, staff_id):
    
    uid = force_str(urlsafe_base64_decode(uidb64))
    contact = force_str(urlsafe_base64_decode(contact))
    consent_type = force_str(urlsafe_base64_decode(consent_type))
    staff_id = force_str(urlsafe_base64_decode(staff_id))

    try:  
        customer_obj = customer.objects.get(pk=uid)
    except Exception as e:
        customer_obj = None
        raise Exception(str(e))

    try:
        staff_obj = User.objects.get(pk=staff_id)
        print('Staff exist')
    except Exception as e:
        staff_obj = None

    if customer_obj and generate_token.check_token(customer_obj,token):
        print('Customer exist')
        return [uid, contact, consent_type, staff_id]

class Consent(APIView):
    def post(self, request):
        try:
            # staff_id -> nurse id
            staff_id = request.data.get('staff_id')
            customer_id = int(request.data.get('customer_id'))
            consent_type = request.data.get('consent_type')
            consent_destination = request.data.get('consent_destination')
            customer_obj = customer.objects.get(id=customer_id)
            custom_user_obj = custom_user.objects.get(user_id=customer_obj)
        except Exception as error:
            logging.error(f'Error at giving adult pdf consent : {error}')
            raise error

        # check active consent
        active_consent_obj = consent.objects.filter(user_id = customer_id).filter(status='active').order_by('-created_at')
        if len(active_consent_obj):
            return JsonResponse({'msg': 'Consent has already been given.', 'msg_i18n':'instruction.alreadyHaveActiveConsent'})
        # create adult pdf
        try:
            amount_consent = consent.objects.filter(user_id = customer_id).order_by('created_at')
            last = amount_consent.last().real_path.split('_')[4][0:2]
            running_number = format(int(last) + 1, '02d')
        except:
            running_number = "01"

        real_path = cs.consent_adult_create_pdf(request, customer_id, custom_user_obj, running_number)
        use_hash, key = hash_route_to_view_pdf_consent(real_path)
        owner_pwd = LIST_PROTECTED_PDF_PWD[random.randint(0, 4)]
        
        try:
            pdf_file_name = real_path.split('/')[2]
            logging.info('{} is using "{}" for encryption.'.format(pdf_file_name, owner_pwd))
            consent_file =  os.path.join(PROJECT_DIR, f'protected/client/{real_path}')
            renamed_consent_file = os.path.join(PROJECT_DIR, f"protected/client/u_{format(customer_id, '08d')}/consent/renamed.pdf")
            protected_file = os.path.join(PROJECT_DIR, f"protected/client/u_{format(customer_id, '08d')}/consent/{pdf_file_name}")
            os.rename(consent_file, renamed_consent_file)
            encrypt_pdf(renamed_consent_file, owner_pwd, protected_file)
            os.remove(renamed_consent_file)
        except Exception as error:
            logging.error(f'Error at encrypt pdf consent adult: {error}')
            raise error

        try:
            consent_obj = consent()
            consent_obj.hash_path = use_hash
            consent_obj.key = key
            consent_obj.real_path = real_path
            consent_obj.status = 'active'
            consent_obj.version = 'TH01' if custom_user_obj.pref_lang == 'thai' else 'ENG01'
            consent_obj.user = customer_obj
            consent_obj.consent_date = date.today().strftime("%Y-%m-%d")
            consent_obj.protected_pwd = LIST_PROTECTED_PDF_PWD.index(owner_pwd)
            consent_obj.type = consent_type
            consent_obj.consent_destination = consent_destination
            consent_obj.requester = staff_id
            consent_obj.save()
            logging.info(f'Customer (id:{customer_id}) was giving consent.')
        except Exception as error:
            logging.error(f'Error at saving consent data to DB: {error}')
            raise error
        return JsonResponse({'msg': 'Create consent success', 'msg_i18n':'success.givenConsent'})
    
    @method_decorator(csrf_protect)
    def put(self, request):
        customer_id = int(request.query_params.get('customer_id'))
        consent_obj = consent.objects.filter(user_id = customer_id).filter(status='active').order_by('created_at')
        if len(consent_obj):
            consent_obj[0].status = 'archived'
            consent_obj[0].withdrawn_at = datetime.now()
            consent_obj[0].save()
            logging.info(f'Customer (id: {customer_id}) consent are withdrawn by {request.user}.')
            return JsonResponse({'msg': 'Withdraw consent success.'})
        return JsonResponse({'msg': 'Withdraw consent failed.'})

class ConsentInfo(APIView):
    def get(self, request):
        try:
            user_id = int(request.query_params.get('user_id'))
            consent_obj = consent.objects.filter(user_id=user_id).order_by('-created_at')
            filter_consent_obj = consent_obj.filter(status = 'active')
            customer_obj = customer.objects.get(id=user_id)
            custom_user_obj = custom_user.objects.get(user_id=customer_obj)
            staff_obj = User.objects.filter(id=filter_consent_obj[0].requester)
            staff_data = AccountSerializer(staff_obj[0]).data if len(staff_obj) else {'id':None, 'first_name':None, 'middle_name':None, 'last_name':None, 'role':None, 'affiliate' :None, 'location':None, 'email':None, 'mobile':None}
            if len(filter_consent_obj):
                is_consent_store_in_sys = os.path.exists(os.path.join(settings.BASE_DIR, 'protected/client/', filter_consent_obj[0].real_path))
                if not is_consent_store_in_sys:
                    logging.info('Activate create PDF with status active but not store in system (adult) !!!')
                    amount_consent = consent.objects.filter(user_id=user_id).order_by('created_at')
                    last = amount_consent.last().real_path.split('_')[4][0:2]
                    running_number = format(int(last), '02d')
                    owner_pwd = LIST_PROTECTED_PDF_PWD[int(filter_consent_obj[0].protected_pwd)]
                    # create adult pdf
                    real_path = cs.consent_adult_create_pdf(request, user_id, custom_user_obj, running_number, filter_consent_obj[0].consent_date)
                    # encrpyt pdf
                    pdf_file_name = real_path.split('/')[2]
                    logging.info('{} is using "{}" for encryption.'.format(pdf_file_name, owner_pwd))
                    consent_file =  os.path.join(PROJECT_DIR, f'protected/client/{real_path}')
                    renamed_consent_file = os.path.join(PROJECT_DIR, f"protected/client/u_{format(user_id, '08d')}/consent/renamed.pdf")
                    protected_file = os.path.join(PROJECT_DIR, f"protected/client/u_{format(user_id, '08d')}/consent/{pdf_file_name}")
                    os.rename(consent_file, renamed_consent_file)
                    encrypt_pdf(renamed_consent_file, owner_pwd, protected_file)
                    os.remove(renamed_consent_file)
                logging.info(f'Customer (id:{user_id}) was viewing consent info.')
                return JsonResponse({
                    'amount': len(consent_obj),
                    'file_path': os.path.join(filter_consent_obj[0].hash_path, filter_consent_obj[0].real_path),
                    'destination': filter_consent_obj[0].consent_destination if not filter_consent_obj[0].type == 'client_app' else 'client.modgut.com',
                    'type': filter_consent_obj[0].type,
                    'requester': staff_data,
                    'consent_date': filter_consent_obj[0].consent_date
                    })
        except Exception as error:
            logging.error(f'Error at get consent info: {error}')
            return JsonResponse({'msg': 'Get consent failed.'})

class ActiveConsent(APIView):
    def get(self, request):
        try:
            user_id = int(request.query_params.get('user_id'))
            consent_obj = consent.objects.filter(user_id=user_id, status = 'active').order_by('-created_at')
            logging.info(f'System was checking for active consent of customer (id: {user_id}).')
            return JsonResponse({
                    'is_active': len(consent_obj) > 0,
                    })
        except Exception as error:
            logging.error(f'Error at get consent info: {error}')
            return JsonResponse({'msg': 'Get consent failed.'})


class ConsentURL(APIView):
    def get(self, request):
        try:
            uidb64 = request.query_params.get('uidb64')
            token = request.query_params.get('token')
            contact = request.query_params.get('contact')
            consent_type = request.query_params.get('consent_type')
            staff_id = request.query_params.get('staff_id')
            [uid, contact_val, cs_type, sid] = decrypt_customer_info(request, uidb64, token, contact, consent_type, staff_id)
            customer_obj = customer.objects.get(id=uid)
            logging.info(f'Customer ({customer_obj.first_name} {customer_obj.last_name}) was going to give consent.')
            customer_obj = UserInfoSerializer(customer_obj)
            return JsonResponse({
                    'uid': uid,
                    'contact': contact_val,
                    'consent_type': cs_type,
                    'staff_id': sid,
                    'customer_info': customer_obj.data,
                }, safe=False)
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': str(e),
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    # TODO: Uncomment and implement when sending with email/sms
    # @method_decorator(csrf_protect)
    def post(self, request):
        try:
            customer_id = int(request.query_params.get('customer_id'))
            # TODO: Uncomment the next line and delete the next two lines
            # contact = request.query_params.get('contact')
            contact = 'abc@gmail.com'

            
            # TODO: Uncomment the next two line and delete the next three line
            # staff_id -> nurse id
            # staff_id = int(request.query_params.get('staff_id'))
            staff_id = 1
            
            
            consent_type = request.query_params.get('consent_type')
            customer_obj = customer.objects.get(id=customer_id)
            url = generate_url_consent_slug(request, customer_obj, contact, consent_type, staff_id)
            logging.info(f'System was generating cosent url slug ({url}) to Customer (id:{customer_id}).')
            return JsonResponse({
                    'url': url,
                    })
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': str(e),
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

def get_report_consent(request, report_hash, report_name):

    if request.method == "GET":

        pdf_obj = get_object_or_404(consent, hash_path=report_hash, real_path=report_name)
        pdf_path = pdf_obj.real_path


        if settings.DEBUG:
            # Serve file directly
            f = open(os.path.join(settings.BASE_DIR, 'protected/client/', pdf_path), 'rb')
            return FileResponse(f)

        # Tell NGINX to serve file
        response = HttpResponse()
        response["X-Accel-Redirect"] = '/protected/client/' + pdf_path
        response["Content-Type"] = 'application/pdf'
        return response