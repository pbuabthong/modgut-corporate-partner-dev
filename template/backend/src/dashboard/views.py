# Django libs
from django.shortcuts import render
from django.http import JsonResponse
from rest_framework import status
from rest_framework.views import APIView
from django.db.models import Count

# other libs
import logging, json, os
import pandas as pd

# import model
from user_account.models import customer
from mykits.models import lab_test
from consents.models import consent

# import utility function
from dashboard.preparing_data import *

# Create your views here.
class Dashboard_data(APIView):

    def get(self, request):
        try:
            # affiliate name (for grouping and agg data)
            affiliate_id = ""

            # get current month
            current_time = pd.Timestamp.now(tz='Asia/Bangkok')
            current_month = pd.to_datetime(f"{current_time.year}-{current_time.month}-01", utc=True)
            
            # [Todo] get current user_id for permission
            # print(request.user.id)
            
            # count customer
            df_customer = pd.DataFrame(list(customer.objects.select_related('affiliate_customer').values()))
            previous_month_customer, all_customer = count_customer(current_month, df_customer, affiliate_id)

            # # [Todo] count customer for each Partner --> Affiliate (Table: customer join affiliate_customer)
            # count_affiliate_customer = group_affiliate_customer(pd.DataFrame(list(customer.objects.select_related('affiliate_customer').values())))

            # query lab_test where affiliate_id is not null (lab_test.objects.exclude(affiliate_id__isnull=True))
            df_lab_test = pd.DataFrame(list(lab_test.objects.all().values()))
            count_status, count_success, previous_month_lab_test, all_lab_test = count_lab_test(current_month, df_lab_test, affiliate_id)

            # count consents
            df_active_consent = pd.DataFrame(list(consent.objects.select_related('customer', 'affiliate_customer').filter(status='active').values()))
            previous_month_consent, all_consent = count_consent(current_month, df_active_consent, affiliate_id)

            # count test_package
            test_package, affiliate_list = mockup_treemap_data()

            # return data
            data = dict(
                affiliate_id                = affiliate_id,
                current_month               = f"{current_month.month_name()} {current_month.year}",
                customer                    = dict(previous_month_customer=previous_month_customer, all_customer=all_customer),
                consent                     = dict(previous_month_consent=previous_month_consent, all_consent=all_consent),
                lab_test                    = dict(count_status=count_status, count_success=count_success, previous_month_lab_test=previous_month_lab_test, all_lab_test=all_lab_test),
                test_packages               = dict(affiliate=affiliate_list, test_package=test_package)
                # affiliate_customer          = count_affiliate_customer,
            )

            # save json file (D:\TBI\working-space\modgut_corporate_partner\template\frontend\src\mocks\dashboard.json)
            with open("../../frontend/src/mocks/dashboard.json", "w") as outfile: 
                json.dump(data, outfile, indent=4)

            # test render
            return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})
        
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of customers',
                'error_i18n': 'error.getCustomerList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
# api/dashboard/{user_id}