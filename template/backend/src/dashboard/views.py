# Django libs
from django.shortcuts import render
from django.http import JsonResponse
from rest_framework import status
from rest_framework.views import APIView

# other libs
import logging
import pandas as pd

# import model
from user_account.models import customer
from mykits.models import lab_test

# import utility function
from dashboard.preparing_data import *

# Create your views here.
class Dashboard_data(APIView):

    def get(self, request):
        try:

            # df_customer = pd.DataFrame(list(customer.objects.all().values()))
            # df_customer = df_customer.to_dict('list')
            # print(type(df_customer))

            # query lab_test
            df_lab_test = pd.DataFrame(list(lab_test.objects.all().values()))
            count_status, count_success = prepare_lab_test_data(df_lab_test)

            # return data
            data = dict(
                lab_test    = count_status.to_dict('list'),
                success     = count_success.to_dict('list'),
            )

            # test render
            return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})
        
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of customers',
                'error_i18n': 'error.getCustomerList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            