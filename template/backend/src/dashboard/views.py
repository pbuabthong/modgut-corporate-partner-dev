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
from affiliate.models import affiliate, affiliate_customer

# import utility function
from dashboard.preparing_data import *

# Create your views here.
class Dashboard_data(APIView):

    def get(self, request):
        try:
            
            # # user checker (partner_id=1, belong_admin_unit=True, affiliate_id=2)
            # print(f"User name: {request.user.id}")
            # print(f"Is admin unit: {request.user.belong_admin_unit}")
            # print(f"Affiliate name: {request.user.affiliate.name}")
            # print(f"Affiliate id: {request.user.affiliate_id}")
            # print(f"Partner id: {request.user.partner_id}")

            # Filter affiliate
            filter_aff = request.query_params.get("filter_affiliate", None)
            print(f"Filter affiliate: {filter_aff}")
            
            # Check if the user belongs to an admin unit
            if request.user.belong_admin_unit:
                # If filter_aff is not provided, query all affiliate names
                if filter_aff is None:
                    affiliate_list = list(affiliate.objects.filter(partner=request.user.partner_id).values_list('name', flat=True))
                else:
                    # If filter_aff is provided, filter the affiliates based on the name
                    affiliate_list = [affiliate.objects.filter(name=filter_aff, partner=request.user.partner_id).values()[0]['name']]
            else:
                # If the user does not belong to an admin unit, use the user's affiliate name
                affiliate_list = [request.user.affiliate.name]
            print(affiliate_list)

            # get current month
            current_time = pd.Timestamp.now(tz='Asia/Bangkok')
            current_month = pd.to_datetime(f"{current_time.year}-{current_time.month}-01", utc=True)

            # get custom user id from affiliate_customer
            list_customer_id = list(affiliate_customer.objects.filter(affiliate__name__in=affiliate_list).values_list('customer_id', flat=True))
            print(f"number of list_customer_id: {len(list_customer_id)}")
            

            # count customer
            previous_6_month_customer, previous_month_customer, all_customer = count_customer(current_month, list_customer_id)

            # count consent
            previous_month_consent, all_consent = count_consent(current_month, list_customer_id)

            # count test_package
            previous_month_lab_test, all_lab_test = count_test_package(current_month, affiliate_list)


            # # # query lab_test where affiliate_id is not null (lab_test.objects.exclude(affiliate_id__isnull=True))
            # # df_lab_test = pd.DataFrame(
            # #     list(
            # #         lab_test.objects
            # #         .filter(
            # #             # affiliate_id__id=user_data['affiliate_id'],
            # #             # affiliate_id__partner__id=user_data['partner_id']
            # #         )
            # #         .values()
            # #     )
            # # )
            # # count_status, count_success, previous_month_lab_test, all_lab_test = count_lab_test(current_month, df_lab_test)

            # # # count consents
            # # df_active_consent = pd.DataFrame(
            # #     list(
            # #         consent.objects
            # #         .filter(
            # #             status='active',
            # #             # user__parent__id=user_data['affiliate_id'], 
            # #             # user__parent__partner__id=user_data['partner_id']
            # #         )
            # #         .values()
            # #     )
            # # )
            # # previous_month_consent, all_consent = count_consent(current_month, df_active_consent)

            # # # mockup count test_package
            # # test_package, affiliate_list = mockup_treemap_data()

            # # # mockup time series data
            # # filter_package = {"test_package": []}
            # # ts_data = mockup_time_series_data(user_data, filter_package)

            # return data
            data = dict(
                affiliate_id                = request.user.affiliate_id,
                affiliate_list              = affiliate_list,
                current_month               = f"{current_month.month_name()} {current_month.year}",
                customer                    = dict(previous_6_month_customer=previous_6_month_customer, previous_month=previous_month_customer, all=all_customer),
                consent                     = dict(previous_month=previous_month_consent, all=all_consent),
                lab_test                    = dict(previous_month=previous_month_lab_test, all=all_lab_test),
                # order_status                = count_status,
                # success_status              = count_success,
                # test_packages               = test_package,
                # time_series                 = ts_data
            )

            # data = mockup_dashboard_data(user_data, filter_affiliate, current_time, current_month)

            # # # save json file (D:\TBI\working-space\modgut_corporate_partner\template\frontend\src\mocks\dashboard.json)
            # # print("save mockup dashboard data")
            # # with open("../../frontend/src/mocks/dashboard.json", "w") as outfile: 
            # #     json.dump(data, outfile, indent=4)

            # test render
            return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})
        
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of customers',
                'error_i18n': 'error.getCustomerList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
# api/dashboard/{user_id}