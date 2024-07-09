from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from authentication.decorators import permission_required

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated


from affiliate.models import affiliate, affiliate_customer

from dashboard.utils.preparing_data import *

import pandas as pd
import logging

logging = logging.getLogger(__name__)


class Overview(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    @method_decorator(permission_required("custom_view_dashboard"))
    def get(self, request):
        try:
            
            # Filter affiliate
            affiliate_id = request.query_params.get("affiliate_id", None) if request.user.belong_admin_unit else request.user.affiliate.id
            package = request.query_params.get("package", None)
            
            # Check if the user belongs to an admin unit
            if request.user.belong_admin_unit:
                # If filter_aff is not provided, query all affiliate names
                if affiliate_id is None:
                    list_affiliate_name = list(affiliate.objects.filter(partner=request.user.partner_id).values_list('name_en', flat=True))
                else:
                    # If filter_aff is provided, filter the affiliates based on the name
                    list_affiliate_name = list(affiliate.objects.filter(id=affiliate_id, partner=request.user.partner_id).values_list('name_en', flat=True))
            else:
                # If the user does not belong to an admin unit, use the user's affiliate name
                list_affiliate_name = [request.user.affiliate.name_en]

            # get current month
            current_time = pd.Timestamp.now(tz='Asia/Bangkok')
            current_month = pd.to_datetime(f"{current_time.year}-{current_time.month}-01", utc=True)

            # get custom user id from affiliate_customer
            customer_ids = list(affiliate_customer.objects.filter(affiliate__name_en__in=list_affiliate_name).values_list('customer_id', flat=True))
            
            # get affiliate id list
            affiliate_ids = list(affiliate.objects.filter(name_en__in=list_affiliate_name).values_list('id', flat=True))

            # count customer
            previous_6_month_customer, previous_month_customer, all_customer = count_customer(current_month, customer_ids)

            # count consent
            previous_month_consent, all_consent = count_consent(current_month, customer_ids)

            # count register lab_test
            previous_month_lab_test, all_lab_test = count_register_lab_test(current_month, affiliate_ids)

            # count tube status (now have only one stastus: use test_order.modgut_status in db5)
            count_status, success_n_closed_group = count_tube_status(affiliate_ids)

            # count test_package
            test_package = count_test_package(affiliate_ids)

            # time series data
            ts_data, filter_choices = timeseries_data(affiliate_ids, package)

            # return data
            data = dict(
                affiliate_id                = affiliate_id,
                affiliate_list              = list_affiliate_name,
                current_month               = f"{current_month.month_name()} {current_month.year}",
                customer                    = dict(previous_6_months=previous_6_month_customer, previous_month=previous_month_customer, all=all_customer),
                consent                     = dict(previous_month=previous_month_consent, all=all_consent),
                lab_test                    = dict(previous_month=previous_month_lab_test, all=all_lab_test),
                order_status                = count_status,
                success_status              = success_n_closed_group,
                test_packages               = test_package,
                time_series                 = dict(data=ts_data, filter_choices=filter_choices)
            )

            logging.info(f"requester({request.user}) get dashboard data successfully")
            return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})
        
        except Exception as e:
            logging.error(f"Error occured while getting dashboard data: {e}")
            return JsonResponse({
                'error': 'Error occured while getting dashboard data',
                'error_i18n': 'getDashboard'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class KitTimeSeries(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    @method_decorator(permission_required("custom_view_dashboard"))
    def get(self, request):
        """
        Get time series data for registered kits
        """
        try:
            affiliate_id = request.query_params.get("affiliate_id", None)
            package = request.query_params.get("package", None)

            # Check if the user belongs to an admin unit
            if request.user.belong_admin_unit:
                # If filter_aff is not provided, query all affiliate names
                if affiliate_id is None:
                    list_affiliate_name = list(affiliate.objects.filter(partner=request.user.partner_id).values_list('name_en', flat=True))
                else:
                    # If filter_aff is provided, filter the affiliates based on the name
                    list_affiliate_name = list(affiliate.objects.filter(id=affiliate_id, partner=request.user.partner_id).values_list('name_en', flat=True))
            else:
                # If the user does not belong to an admin unit, use the user's affiliate name
                list_affiliate_name = [request.user.affiliate.name_en]

            # get affiliate id list
            affiliate_ids = list(affiliate.objects.filter(name_en__in=list_affiliate_name).values_list('id', flat=True))

            ts_data, filter_choices = timeseries_data(affiliate_ids, package)

            return JsonResponse(dict(data=ts_data, filter_choices=filter_choices), safe=False, json_dumps_params={'ensure_ascii': False})
        
        except Exception as e:
            logging.error(f"Error occured while getting registered kit time series data: {e}")
            return JsonResponse({
                'error': 'Error occured while getting registered kit time series data',
                'error_i18n': 'getKitTimeSeries'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)