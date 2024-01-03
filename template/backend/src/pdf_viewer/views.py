from app_utils.formatter import format_fullname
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
from pdf_viewer.models import pdf_report
from user_profile.models import custom_user
from user_account.models import customer
from consents.models import consent
from affiliate.models import affiliate_customer
from mykits.models import lab_test
from datetime import date, datetime
import json
import os, random, logging

User = get_user_model()

logging = logging.getLogger(__name__)

PROJECT_DIR = settings.BASE_DIR
LIST_PROTECTED_PDF_PWD = settings.LIST_PROTECTED_PDF_PWD

class ReportInfo(APIView):
    def get(self, request):
        try:
            labtest_id = int(request.query_params.get('labtest_id'))
            lab_test_obj = lab_test.objects.filter(id=labtest_id)
            pdf_report_obj = pdf_report.objects.filter(lab_test=lab_test_obj[0])
            if len(pdf_report_obj):
                # logging.info(f'Customer (id:{user_id}) was viewing consent info.')
                return JsonResponse({
                    'file_path': f"{pdf_report_obj[0].hash_path}/{pdf_report_obj[0].real_path}"
                    })
        except Exception as error:
            logging.error(f'Error at get report info: {error}')
            return JsonResponse({'msg': 'Get report failed.'})

class ReportResponse(APIView):

    def get(self, request):
        try:
            # Get parameters from url
            uidb64 = request.query_params.get('uidb64')
            test_kit_code = request.query_params.get("test_kit_code", None)
            if uidb64 is None:
                lab_test_obj = lab_test.objects.filter(hash_code=test_kit_code)
                pdf_report_obj = pdf_report.objects.filter(lab_test=lab_test_obj[0].id)
            else:
                pdf_report_obj = pdf_report.objects.filter(hash_path=uidb64)
            return JsonResponse({
              'file_path': os.path.join(pdf_report_obj[0].hash_path, pdf_report_obj[0].real_path)
            }, safe=False)

        except Exception as error:
            logging.error(f'Error occurred while decrypting report data: {error}')
            return JsonResponse({
                'error': 'Internal server error.',
                'error_i18n': 'error500',
                'info': str(error)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

def get_report(request, report_hash, report_name):

    if request.method == "GET":
        print(report_hash)
        pdf_obj = get_object_or_404(pdf_report, hash_path=report_hash, real_path=report_name)
        pdf_path = pdf_obj.real_path


        if settings.DEBUG:
            # Serve file directly
            f = open(os.path.join(settings.BASE_DIR, 'protected/client/', pdf_path), 'rb')
            print(os.path.join(settings.BASE_DIR, 'protected/client/', pdf_path))
            return FileResponse(f)

        # Tell NGINX to serve file
        response = HttpResponse()
        response["X-Accel-Redirect"] = '/protected/client/' + pdf_path
        response["Content-Type"] = 'application/pdf'
        return response