from django.http import JsonResponse, Http404
from django.shortcuts import get_object_or_404

from qr_code.models import qr_table, MINOR_PACKAGES

from rest_framework.views import APIView, status

import logging

class KitPackage(APIView):

    def get(self, request):
        """
        Getting test kit's package information from D4:qr_table
        """
        try:
            # Get package information from D4:qr_table
            hash_code = request.GET.get('hash_code', None)
            qr_table_obj = get_object_or_404(qr_table, hash_code=hash_code)
            package_id = qr_table_obj.test_package
            package_name = qr_table_obj.get_test_package_display()
            package_account_type = 'family' if qr_table_obj.test_package in MINOR_PACKAGES else 'my'

            result = {
                'package_name': f'{package_id} - {package_name}',
                'package_account_type': package_account_type
            }

            logging.info(f"user '{request.user}' was getting tube '{id}' package type")
            return JsonResponse(result)
        
        # Except when hash_code is not found
        except Http404:
            logging.info(f"user '{request.user}' searched for invalid tube id: '{id}'")
            return JsonResponse({
                'error': 'Invalid tube id',
                'error_i18n': 'error.invalidTubeId'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Except when other error occurs
        except Exception as exception:
            logging.error(f"user '{request.user}' failed to get tube '{id}' dietary package type: {str(exception)}")
            return JsonResponse({
                'error': 'Error occured while getting tube dietary package type',
                'error_i18n': 'error.getTubePackageType'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class KitRegistration(APIView):

    def post(self, request):
        """
        Register new test kit into D3:lab_test
        """