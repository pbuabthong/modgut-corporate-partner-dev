from django.conf import settings
from django.http import JsonResponse
from django.http.response import FileResponse, HttpResponse
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model

from rest_framework.views import APIView
from rest_framework import status

from pdf_viewer.models import pdf_report
from mykits.models import lab_test
import os, logging

User = get_user_model()

logging = logging.getLogger(__name__)

PROJECT_DIR = settings.BASE_DIR
LIST_PROTECTED_PDF_PWD = settings.LIST_PROTECTED_PDF_PWD

class ReportResponse(APIView):

    def get(self, request):
        try:
            # Get parameters from url
            test_kit_code = request.query_params.get("test_kit_code", None)
            lab_test_obj = lab_test.objects.filter(hash_code=test_kit_code)
            pdf_report_obj = pdf_report.objects.filter(lab_test=lab_test_obj[0].id)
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
        pdf_obj = get_object_or_404(pdf_report, hash_path=report_hash, real_path=report_name)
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