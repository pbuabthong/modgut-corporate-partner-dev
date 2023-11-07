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
from affiliate.models import affiliate

# import utility function
from dashboard.preparing_data import *

# Create your views here.
class Dashboard_data(APIView):

    # [ ] Mockup Test package แบบรายเดือน (Timeseries data)
    # [x] แก้เรื่องการ group ค่าที่ return กลับมาสำหรับแต่ละ figure
    # [x] Funnel return status full, short (ref. modgut_corporate_partner/template/frontend/src/mocks/dashboard.json)
    # [ ] จำนวนลูกค้าเพิ่ม diff 3 เดือนย้อนหลัง (3เดือนที่แล้วเพิ่ม X, 2 เดือนที่แล้วเพิ่ม X+n2, 1 เดือนที่แล้วเพิ่ม X+n3)

    def get(self, request):
        try:
            # user checker
            user_data = dict(partner_id=1, belong_admin_unit=True, affiliate_id=2)

            # filter affiliate
            filter_affiliate = None

            # # query all affiliate name from partner
            # affiliate_list = [
            #     i['name'] for i in (
            #         affiliate.objects()
            #         .filter(partner=user_data['partner_id'])
            #         .values('name')
            #     )
            # ]

            # get current month
            current_time = pd.Timestamp.now(tz='Asia/Bangkok')
            current_month = pd.to_datetime(f"{current_time.year}-{current_time.month}-01", utc=True)
            
            # # count customer
            # df_customer = pd.DataFrame(
            #     list(
            #         customer.objects
            #         .filter(
            #             # parent__id=user_data['affiliate_id'], 
            #             # parent__partner__id=user_data['partner_id']
            #         )
            #         .values()
            #     )
            # )
            # previous_3_month_customer, previous_month_customer, all_customer = count_customer(current_time, current_month, df_customer)

            # # query lab_test where affiliate_id is not null (lab_test.objects.exclude(affiliate_id__isnull=True))
            # df_lab_test = pd.DataFrame(
            #     list(
            #         lab_test.objects
            #         .filter(
            #             # affiliate_id__id=user_data['affiliate_id'],
            #             # affiliate_id__partner__id=user_data['partner_id']
            #         )
            #         .values()
            #     )
            # )
            # count_status, count_success, previous_month_lab_test, all_lab_test = count_lab_test(current_month, df_lab_test)

            # # count consents
            # df_active_consent = pd.DataFrame(
            #     list(
            #         consent.objects
            #         .filter(
            #             status='active',
            #             # user__parent__id=user_data['affiliate_id'], 
            #             # user__parent__partner__id=user_data['partner_id']
            #         )
            #         .values()
            #     )
            # )
            # previous_month_consent, all_consent = count_consent(current_month, df_active_consent)

            # # mockup count test_package
            # test_package, affiliate_list = mockup_treemap_data()

            # # mockup time series data
            # filter_package = {"test_package": []}
            # ts_data = mockup_time_series_data(user_data, filter_package)

            # # return data
            # data = dict(
            #     affiliate_id                = user_data['affiliate_id'],
            #     affiliate_list              = affiliate_list,
            #     current_month               = f"{current_month.month_name()} {current_month.year}",
            #     customer                    = dict(previous_3_months_customer=previous_3_month_customer, previous_month=previous_month_customer, all=all_customer),
            #     consent                     = dict(previous_month=previous_month_consent, all=all_consent),
            #     lab_test                    = dict(previous_month=previous_month_lab_test, all=all_lab_test),
            #     order_status                = count_status,
            #     success_status              = count_success,
            #     test_packages               = test_package,
            #     time_series                 = ts_data
            # )

            data = mockup_dashboard_data(user_data, filter_affiliate, current_time, current_month)

            # # save json file (D:\TBI\working-space\modgut_corporate_partner\template\frontend\src\mocks\dashboard.json)
            # print("save mockup dashboard data")
            # with open("../../frontend/src/mocks/dashboard.json", "w") as outfile: 
            #     json.dump(data, outfile, indent=4)

            # test render
            return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})
        
        except Exception as e:
            logging.error(e)
            return JsonResponse({
                'error': 'Error occured while getting list of customers',
                'error_i18n': 'error.getCustomerList'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
# api/dashboard/{user_id}