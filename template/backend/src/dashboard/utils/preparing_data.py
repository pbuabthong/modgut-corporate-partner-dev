from django.db.models import Count
from django.db.models.functions import ExtractMonth, ExtractYear

from user_account.models import customer
from affiliate.models import affiliate
from consents.models import consent
from mykits.models import lab_test

from dashboard.utils.status_mapper import status_dict, status_number, success_n_closed

import calendar
import pytz
import pandas as pd
from datetime import datetime

"""Prepare data"""
def count_customer(current_time, customer_ids):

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
    all_cus = customer.objects.filter(id__in=customer_ids).count()

    # count previous month user in affiliate
    previous_month_cus = customer.objects.filter(date_joined__lt=current_time, id__in=customer_ids).count()

    # count previous 6 months in affiliate
    start_query_date, end_query_date = get_previous_6_months()
    previous_6_month_cus = (
        customer.objects
        .filter(date_joined__range=[start_query_date, end_query_date], id__in=customer_ids)
        .annotate(
            month=ExtractMonth('date_joined'),
            year=ExtractYear('date_joined')
        )
        .values('month', 'year')
        .annotate(count=Count('id'))
        .order_by('year', 'month')
    )

   # Get the current month and year
    current_month = datetime.now().month
    current_year = datetime.now().year

    # Create a list of all months in the range of 6 months from the current month
    months_range = [(current_month - i) % 12 + 1 for i in range(6)]
    years_range = [current_year - (1 if month > current_month else 0) for month in months_range]

    # Convert queryset to list for manipulation
    previous_6_month_cus = list(previous_6_month_cus)

    # For each month in the list, check if the month is in the queryset
    for month, year in zip(months_range, years_range):
        if not any(row['month'] == month and row['year'] == year for row in previous_6_month_cus):
            # If it's not, add it to the queryset with a count of 0
            previous_6_month_cus.append({'month': month, 'year': year, 'count': 0})

    # Sort the list by year and month
    previous_6_month_cus.sort(key=lambda row: (row['year'], row['month']))

    # Remove current month from the list if it exists
    if any(row['month'] == current_month and row['year'] == current_year for row in previous_6_month_cus):
        previous_6_month_cus = [row for row in previous_6_month_cus if row['month'] != current_month or row['year'] != current_year]

    # Get only the last 6 months
    previous_6_month_cus = previous_6_month_cus[-6:]

    # Convert the queryset to a dictionary
    result_previous_6_month_cus = dict(month_year=[], count=[])
    for row in previous_6_month_cus:
        result_previous_6_month_cus['month_year'].append(f"{calendar.month_name[row['month']][:3]}-{row['year']}")
        result_previous_6_month_cus['count'].append(row['count'])
    
    return result_previous_6_month_cus, previous_month_cus, all_cus



def count_consent(current_time, customer_ids):
    
    # count all consent in affiliate
    all_consent = consent.objects.filter(user_id__in=customer_ids, status='active').count()

    # count previous month consent in affiliate
    previous_month_consent = consent.objects.filter(consent_date__lt=current_time, user_id__in=customer_ids).count()

    return previous_month_consent, all_consent



def count_register_lab_test(current_time, affiliate_ids):

    # count all lab_test in affiliate
    all_lab_test = lab_test.objects.filter(affiliate_id__in=affiliate_ids).count()

    # count previous month lab_test in affiliate
    previous_month_lab_test = lab_test.objects.filter(affiliate_id__in=affiliate_ids, register_date__lt=current_time).count()

    return previous_month_lab_test, all_lab_test



def count_test_package(affiliate_ids):

    # count test packegs
    all_test_packs = lab_test.objects.filter(affiliate_id__in=affiliate_ids).values('affiliate_id', 'test_package').annotate(count=Count('test_package'))

    # convert the result to a DataFrame, if empty create empty DataFrame
    all_test_packs_df = pd.DataFrame.from_records(all_test_packs)
    if all_test_packs_df.empty:
        all_test_packs_df = pd.DataFrame(columns=['affiliate_id', 'test_package', 'count'])

    # summary test packages
    summary_test_packs = all_test_packs_df.groupby(by=['test_package'])['count'].sum().reset_index()

    # create suammry dataframe for Treemap
    summary_df = pd.DataFrame(
        dict(
            test_package    = ['Total' for _ in range(summary_test_packs.shape[0] )] + [''],                # parent
            affiliate_id    = summary_test_packs.test_package.tolist() + ['Total'],                         # labels
            count           = summary_test_packs['count'].tolist() + [summary_test_packs['count'].sum()]    # values
        )
    )

    # concat dataframe & transform to dictionary
    count_packages = pd.concat([all_test_packs_df, summary_df]).to_dict('list')

    # Return all empty list instead if its contain only "Total" values
    result_list = sum(list(count_packages.values()), [])
    compare_list = ['Total', '', 0]
    if result_list == compare_list:
        count_packages = dict(affiliate_id=[], test_package=[], count=[])

    return count_packages



def timeseries_data(affiliate_ids, specific_package=None):
    
    # query time series lab_test
    lab_test_objs = lab_test.objects.filter(affiliate_id__in=affiliate_ids)
    if specific_package:
        lab_test_objs = lab_test_objs.filter(test_package=specific_package)
    lab_test_ts = lab_test_objs.values('register_date', 'affiliate_id', 'test_package').annotate(count=Count('test_package')).order_by('register_date')

    # Convert the queryset to a Pandas DataFrame, if empty create empty DataFrame
    lab_test_ts = pd.DataFrame.from_records(lab_test_ts)
    if lab_test_ts.empty:
        lab_test_ts = pd.DataFrame(columns=['register_date', 'affiliate_id', 'test_package', 'count'])

    # calculate for all packages
    if len(affiliate_ids) > 1:
        lab_test_ts = lab_test_ts.groupby(by=['register_date', 'affiliate_id'])['count'].sum().reset_index()

    # look up affiliate name
    name_mapper = {item['id']: item['name_en'] for item in affiliate.objects.filter(id__in=affiliate_ids).values('id', 'name_en')}
    lab_test_ts['affiliate_id'] = lab_test_ts.affiliate_id.map(name_mapper)
    lab_test_ts.rename(columns = {'affiliate_id':'affiliate_name'}, inplace = True)

    # choices for filter
    filter_choices = list(lab_test_ts.test_package.unique()) if "test_package" in lab_test_ts.columns else list(lab_test_ts.affiliate_name.unique())

    return lab_test_ts.to_dict('list'), filter_choices



def count_tube_status(affiliate_ids):

    def prepare_sunburst_data(df):

        # filter success and closed
        filter_df = df.copy()
        filter_df = filter_df[filter_df.short.isin(list(success_n_closed.keys()))]

        # map group
        filter_df['task_group'] = filter_df.short.map(success_n_closed)
        
        return filter_df.drop(columns=['short']).rename(columns={'full':'status'}).to_dict(orient='list'), filter_df['count'].sum()

    # query tube status from d3:lab_test
    count_status = lab_test.objects.filter(affiliate_id__in=affiliate_ids).values('status').annotate(count=Count('id'))

    # Convert the queryset to a Pandas DataFrame, if empty create empty DataFrame
    df_status = pd.DataFrame.from_records(count_status)
    if df_status.empty:
        df_status = pd.DataFrame(columns=['status', 'count'])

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
