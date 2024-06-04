# Django libs
from django.db.models import Count
from django.db.models.functions import ExtractMonth, ExtractYear

# import libs
import calendar
import pandas as pd
from datetime import datetime
import pytz

# import model
from user_account.models import customer
from affiliate.models import affiliate
from consents.models import consent
from mykits.models import lab_test
from test_order.models import test_order

# import variables
from dashboard.status_mapper import status_dict, status_number, success_n_closed

"""Prepare data"""
def count_customer(current_time, list_customer_id):

    def get_previous_6_months():
        previous = 6
        if (current_time.month - previous) <= 0:
            start_query_date    = datetime(current_time.year - 1, current_time.month - previous + 12, 1, tzinfo=pytz.UTC)
            end_query_date      = datetime(current_time.year, current_time.month, 1, tzinfo=pytz.UTC)

        else:
            start_query_date    = datetime(current_time.year, current_time.month - previous, 1)
            end_query_date      = datetime(current_time.year, current_time.month, 1)
        
        return start_query_date, end_query_date
    
    # count all user in affiliate
    all_cus = customer.objects.filter(id__in=list_customer_id).count()

    # count previous month user in affiliate
    previous_month_cus = customer.objects.filter(date_joined__lt=current_time, id__in=list_customer_id).count()

    # count previous 6 months in affiliate
    start_query_date, end_query_date = get_previous_6_months()
    previous_6_month_cus = (
        customer.objects
        .filter(date_joined__range=[start_query_date, end_query_date], id__in=list_customer_id)
        .annotate(
            month=ExtractMonth('date_joined'),
            year=ExtractYear('date_joined')
        )
        .values('month', 'year')
        .annotate(count=Count('id'))
        .order_by('month', 'year')
    )
    result_previous_6_month_cus = dict(month_year=[], count_customer=[])
    for row in previous_6_month_cus:
        result_previous_6_month_cus['month_year'].append(f"{calendar.month_name[row['month']][:3]}-{row['year']}")
        result_previous_6_month_cus['count_customer'].append(row['count'])
    
    return result_previous_6_month_cus, previous_month_cus, all_cus



def count_consent(current_time, list_customer_id):
    
    # count all consent in affiliate
    all_consent = consent.objects.filter(user_id__in=list_customer_id, status='active').count()

    # count previous month consent in affiliate
    previous_month_consent = consent.objects.filter(consent_date__lt=current_time, user_id__in=list_customer_id).count()

    return previous_month_consent, all_consent



def count_register_lab_test(current_time, list_affiliate_id):

    # count all lab_test in affiliate
    all_lab_test = lab_test.objects.filter(affiliate_id__in=list_affiliate_id).count()

    # count previous month lab_test in affiliate
    previous_month_lab_test = lab_test.objects.filter(affiliate_id__in=list_affiliate_id, register_date__lt=current_time).count()

    return previous_month_lab_test, all_lab_test



def count_test_package(list_affiliate_id):

    # count test packegs
    all_test_packs = lab_test.objects.filter(affiliate_id__in=list_affiliate_id).values('affiliate_id', 'test_package').annotate(count=Count('test_package'))

    # convert the result to a DataFrame
    all_test_packs_df = pd.DataFrame.from_records(all_test_packs)

    # summary test packages
    summary_test_packs = all_test_packs_df.groupby(by=['test_package'])['count'].sum().reset_index()

    # create suammry dataframe for Treemap
    summary_df = pd.DataFrame(
        dict(
            test_package    = ['total' for _ in range(summary_test_packs.shape[0] )] + [''],                # parent
            affiliate_id    = summary_test_packs.test_package.tolist() + ['total'],                         # labels
            count           = summary_test_packs['count'].tolist() + [summary_test_packs['count'].sum()]    # values
        )
    )

    # concat dataframe & transform to dictionary
    count_packages = pd.concat([all_test_packs_df, summary_df]).to_dict('list')

    return count_packages



def timeseries_data(list_affiliate_id):
    
    # query time series lab_test
    lab_test_ts = lab_test.objects.filter(affiliate_id__in=list_affiliate_id).values('register_date', 'affiliate_id', 'test_package').annotate(count=Count('test_package')).order_by('register_date')

    # Convert the queryset to a Pandas DataFrame
    lab_test_ts = pd.DataFrame.from_records(lab_test_ts)

    # calculate for all packages
    if len(list_affiliate_id) > 1:
        lab_test_ts = lab_test_ts.groupby(by=['register_date', 'affiliate_id'])['count'].sum().reset_index()

    # look up affiliate name
    name_mapper = {item['id']: item['name_en'] for item in affiliate.objects.filter(id__in=list_affiliate_id).values('id', 'name_en')}
    lab_test_ts['affiliate_id'] = lab_test_ts.affiliate_id.map(name_mapper)
    lab_test_ts.rename(columns = {'affiliate_id':'affiliate_name'}, inplace = True)

    # choices for filter
    filter_choices = list(lab_test_ts.test_package.unique()) if "test_package" in lab_test_ts.columns else list(lab_test_ts.affiliate_name.unique())

    return lab_test_ts.to_dict('list'), filter_choices



def count_tube_status(list_affiliate_id):

    def prepare_sunburst_data(df):

        # filter success and closed
        filter_df = df.copy()
        filter_df = filter_df[filter_df.short.isin(list(success_n_closed.keys()))]

        # map group
        filter_df['task_group'] = filter_df.short.map(success_n_closed)
        
        return filter_df.drop(columns=['short']).rename(columns={'full':'status'}).to_dict(orient='list'), filter_df['count'].sum()

    # query tube status from d3:lab_test
    count_status = lab_test.objects.filter(affiliate_id__in=list_affiliate_id).values('status').annotate(count=Count('id'))


    # Convert the queryset to a Pandas DataFrame
    df_status = pd.DataFrame.from_records(count_status)

    # Fill the missing status with 0
    status_list = [status for status in status_dict.keys() if status not in success_n_closed.keys() and status not in df_status.status.tolist()]
    for status in status_list:
        df_status.loc[len(df_status.index)] = [status, 0]

    # map status to full status and ordering
    df_status['full']           = df_status.status.map(status_dict)
    df_status['status_order']   = df_status.status.map(status_number)

    # rename and drop columns
    df_status = df_status.sort_values(by=['status_order'], ascending=[True])
    df_status.rename(columns = {'status':'short'}, inplace = True)
    df_status.drop(columns=['status_order'], inplace = True)

    # prepare sunbrust
    sunburst_data, count_success_closed = prepare_sunburst_data(df_status)

    # create success and closed group
    df_status.loc[len(df_status.index)] = ['Successful or Closed', count_success_closed, 'Successful or Closed']
    df_status = df_status[~df_status.short.isin(list(success_n_closed.keys()))]

    # format result
    df_status       = df_status.to_dict(orient='list')
    count_status    = dict(status={'full': df_status['full'], 'short': df_status['short']}, count=df_status['count'])

    return count_status, sunburst_data
