# Django libs
from django.db.models import Count
from django.db.models.functions import ExtractMonth, ExtractYear

# import libs
import calendar
import pandas as pd
from datetime import datetime

# import model
from user_account.models import customer
from affiliate.models import affiliate
from consents.models import consent
from mykits.models import lab_test
from test_order.models import test_order

# import variables
from dashboard.status_mapper import modgut_status_dict, modgut_status_number, success_n_closed

"""Prepare data"""
def count_customer(current_time, list_customer_id):

    def get_previous_6_months():
        previous = 6
        if (current_time.month - previous) <= 0:
            start_query_date    = datetime(current_time.year - 1, current_time.month - previous + 12, 1)
            end_query_date      = datetime(current_time.year, current_time.month, 1)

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
    name_mapper = {item['id']: item['name'] for item in affiliate.objects.filter(id__in=list_affiliate_id).values('id', 'name')}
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

    # look up lab_test.id from list_affiliate_id
    list_lab_test_id = list(lab_test.objects.filter(affiliate_id__in=list_affiliate_id).values_list('id', flat=True))

    # query tube status from test_order (d5)
    count_status = test_order.objects.filter(lab_test_id__in=list_lab_test_id).values('mg_status').annotate(count=Count('lab_test_id'))

    # Convert the queryset to a Pandas DataFrame
    df_status = pd.DataFrame.from_records(count_status)

    # map status to full status and ordering
    df_status['full']           = df_status.mg_status.map(modgut_status_dict)
    df_status['status_order']   = df_status.mg_status.map(modgut_status_number)

    # rename and drop columns
    df_status = df_status.sort_values(by=['status_order'], ascending=[True])
    df_status.rename(columns = {'mg_status':'short'}, inplace = True)
    df_status.drop(columns=['status_order'], inplace = True)

    # prepare sunbrust
    sunburst_data, count_success_closed = prepare_sunburst_data(df_status)

    # create success and closed group
    df_status.loc[len(df_status.index)] = ['Successful_or_Closed', count_success_closed, 'Successful_or_Closed']
    df_status = df_status[~df_status.short.isin(list(success_n_closed.keys()))]

    # format result
    df_status       = df_status.to_dict(orient='list')
    count_status    = dict(status={'full': df_status['full'], 'short': df_status['short']}, count=df_status['count'])

    return count_status, sunburst_data


# """Mockup dashboard data"""
# def mockup_dashboard_data(user_data, filter_affiliate, current_time, current_month):
#     # LOAD DATA (data_keys = ['customer', 'lab_test', 'consent', 'time_series'])
#     def load_data():
#         path = os.path.join(os.getcwd(), "dashboard/mockup_data/mockup_dashboard_data.json")
#         with open(path, 'r') as f: all_data = json.load(f)
#         customer    = format_date(pd.DataFrame(all_data['customer']))
#         lab_test    = pd.DataFrame(all_data['lab_test'])
#         consent     = format_date(pd.DataFrame(all_data['consent']))
#         time_series = format_date(pd.DataFrame(all_data['time_series']))
#         # treemap     = mockup_treemap_data(ts_df=time_series)
#         return customer, lab_test, consent, time_series

#     # FORMAT DATE
#     def format_date(df):
#         df['date'] = pd.to_datetime(df.date, format="%Y-%m-%d")
#         return df
    
#     # CREATE TREEMAP DATA
#     def mockup_treemap_data(ts_df):
#         df_1                = ts_df.copy().groupby(by=['test_package', 'affiliate']).count_tube.sum().reset_index(name='count_tube')
#         all_test_package    = ts_df.copy().groupby(by=['test_package']).count_tube.sum().reset_index(name='count_tube')
#         df_2 = pd.DataFrame(
#             dict(
#                 test_package    = ['total' for _ in range(all_test_package.shape[0] )] + [''],
#                 affiliate       = all_test_package.test_package.tolist() + ['total'],
#                 count_tube      = all_test_package.count_tube.tolist() + [all_test_package.count_tube.sum()]
#             )
#         )
#         return pd.concat([df_1, df_2]).to_dict(orient='list')
    
#     # PREPARE CUSTOMER DATA
#     def prepare_customer(customer_df):
#         all_cus         = int(customer_df.iloc[:, 1:].sum().sum())
#         previous_cus    = int(customer_df.loc[customer_df.date < current_month.to_datetime64()].iloc[:, 1:].sum().sum())

#         # GET PREVIOUS 3 MONTHS
#         previous = 6
#         if (current_time.month - previous) <= 0:
#             start_query_date    = pd.to_datetime(datetime(current_time.year - 1, current_time.month - previous + 12, 1), utc=True).to_datetime64()
#             end_query_date      = pd.to_datetime(datetime(current_time.year, current_time.month, 1), utc=True).to_datetime64()

#         else:
#             start_query_date    = pd.to_datetime(datetime(current_time.year, current_time.month - previous, 1), utc=True).to_datetime64()
#             end_query_date      = pd.to_datetime(datetime(current_time.year, current_time.month, 1), utc=True).to_datetime64()
        
#         previous_6_month                   = customer_df.copy().loc[(customer_df.date >= start_query_date) & (customer_df.date < end_query_date)]
#         previous_6_month['month']          = previous_6_month.date.dt.month
#         previous_6_month['year']           = previous_6_month.date.dt.year
#         previous_6_month['month-year']     = previous_6_month.date.dt.strftime('%b-%Y')
#         previous_6_month                   = previous_6_month.drop(columns=['date', 'month', 'year']).groupby('month-year').sum().reset_index()
#         previous_6_month['count_customer'] = previous_6_month.iloc[:, 1:].sum(axis=1)
#         previous_6_month                   = previous_6_month[['month-year', 'count_customer']].to_dict(orient='list')
#         return all_cus, previous_cus, previous_6_month

#     # PREPARE LAB-TEST DATA
#     def prepare_lab_test(lab_test_df, customer_df):
#         # Status order
#         status_order = {
#             'Preparation'                       : 1,
#             'Collected Sample'                  : 2,
#             'Delivered'                         : 3,
#             'Received to Lab'                   : 4,
#             'In Process of Analysis'            : 5,

#             # Problem
#             'Make Offer and Inform Client to Collect New Sample'    : 6,
#             'Wait to Collect New Sample'                            : 7,
#             'Receive Payment and Place Replacement Order'           : 8,
#             'Place Replacement Order'                               : 9,
#             'Prepare Replacement'                                   : 10,

#             # Successful or Closed
#             'Successful or Closed'              : 11,
#             'Successful Report'                 : 11,
#             'Successful Report & To See Doctor' : 11,
#             'Consulted Doctor'                  : 11,
#             'Closed w Send Replc'               : 11,
#             'Closed with Refund'                : 11,
#             'Canceled'                          : 11, 
#             'Complete Order'                    : 11
#         }

#         # Status short
#         status_short = {
#             'Preparation'                       : 'Preparation',
#             'Collected Sample'                  : 'Collected Sample',
#             'Delivered'                         : 'Delivered',
#             'Received to Lab'                   : 'Received to Lab',
#             'In Process of Analysis'            : 'In Process of Analysis',

#             # Problem
#             'Make Offer and Inform Client to Collect New Sample'    : 'Make Offer and Inform Client',
#             'Wait to Collect New Sample'                            : 'Wait to Collect New Sample',
#             'Receive Payment and Place Replacement Order'           : 'Receive Payment',
#             'Place Replacement Order'                               : 'Place Replacement Order',
#             'Prepare Replacement'                                   : 'Prepare Replacement',

#             # Successful or Closed
#             'Successful or Closed'              : 'Successful or Closed'
#         }

#         # Funnel data
#         funnel_data = lab_test_df.copy()
#         funnel_data['status'] = funnel_data.status.apply(
#             lambda row: "Successful or Closed" 
#             if (('Successful' in row) or ('Consulted' in row) or ('Complete' in row) or ('Closed' in row) or ('Canceled' in row)) 
#             else row
#         )
#         funnel_data                     = funnel_data.groupby(by=['status']).sum().reset_index()
#         funnel_data['All_Affiliate']    = funnel_data.iloc[:, 1:].sum(axis=1)
#         funnel_data['status_order']     = funnel_data.status.map(status_order)
#         funnel_data                     = funnel_data.sort_values(by=['status_order'], ascending=[True]).drop(columns=['status_order'])
#         # Add short status
#         funnel_data['short']            = funnel_data.status.map(status_short)
#         funnel_data                     = funnel_data.rename(columns={"status": "full"})
#         funnel_data                     = funnel_data.to_dict('list')

#         # sunburst data
#         # define group
#         group = ['Successful Report', 'Successful Report & To See Doctor', 'Consulted Doctor', 'Complete Order', 'Closed', 'Closed w Send Replc', 'Closed with Refund', 'Canceled']

#         # copy dataframe and count rows of status
#         successful_close_group                  = lab_test_df.copy().query(f"status in {group}")
#         successful_close_group['All_Affiliate'] = successful_close_group.iloc[:, 1:].sum(axis=1)
#         # assign values for column task_group
#         successful_close_group['task_group']    = successful_close_group.status.apply(lambda row: 'Closed' if (('Closed' in row) or ('Canceled' in row)) else 'Successful')

#         # calculate percent for each group
#         total_counts                            = successful_close_group.groupby('task_group')['All_Affiliate'].transform('sum')
#         successful_close_group['percentage']    = (successful_close_group['All_Affiliate'] / total_counts) * 100
#         successful_close_group                  = successful_close_group.sort_values(by=['percentage'], ascending=[False])

#         # Lab test all & previous
#         all_lab_test         = int(customer_df.iloc[:, 1:].sum().sum())
#         previous_lab_test    = int(customer_df.loc[customer_df.date < current_month.to_datetime64()].iloc[:, 1:].sum().sum())

#         # Format return dict
#         format_funnel_data  = dict(
#             status          = dict(full = funnel_data['full'], short = funnel_data['short']), 
#             count_status    = funnel_data['All_Affiliate']
#         )

#         sunbursh_data = successful_close_group[['status', 'task_group', 'percentage', 'All_Affiliate']].rename(columns={'All_Affiliate':'count_status'})
#         sunbursh_data = sunbursh_data.to_dict("list")

#         return format_funnel_data, sunbursh_data, all_lab_test, previous_lab_test

#     # PREPARE CONSENT DATA
#     def prepare_consent_data(consent_df):
#         all_consent             = consent_df.iloc[:, 1:].sum().sum()
#         previous_month_consent  = consent_df.loc[consent_df.date < current_month.to_datetime64()].iloc[:, 1:].sum().sum()
#         return int(all_consent), int(previous_month_consent)

#     # VALIDATE PRIVILEGE & QUERY
#     def query_data(customer, lab_test, consent, time_series):
#         # calculate percent for each group
#         if user_data['belong_admin_unit'] == True and filter_affiliate == None:
#             time_series_all_test_packs = time_series.copy().groupby(['date', 'affiliate']).count_tube.sum().reset_index(name='count_tube')
#             time_series_all_test_packs = time_series_all_test_packs.to_dict("list")
#         else:
#             # filter
#             aff         = f"Affiliate_{filter_affiliate}" if filter_affiliate != None else f"Affiliate_{user_data['affiliate_id']}"
#             customer    = customer[['date', aff]]
#             lab_test    = lab_test[['status', aff]]
#             consent     = consent[['date', aff]]
#             time_series = time_series.loc[time_series.affiliate == aff]
#             time_series_all_test_packs  = None
            
#         treemap         = mockup_treemap_data(time_series)
#         affiliate_list  = time_series.copy().affiliate.unique().tolist()
        
#         return customer, lab_test, consent, time_series, time_series_all_test_packs, treemap, affiliate_list

#     #  PREPARING
#     customer, lab_test, consent, time_series                                                        = load_data()
#     customer, lab_test, consent, time_series, time_series_all_test_packs, treemap, affiliate_list   = query_data(customer, lab_test, consent, time_series)
#     customer_all_cus, customer_previous_cus, customer_previous_6_month                              = prepare_customer(customer_df=customer)
#     consent_all_consent, consent_previous_month_consent                                             = prepare_consent_data(consent_df=consent)

#     funnel_data, sunbursh_data, all_lab_test, previous_lab_test                                     = prepare_lab_test(lab_test_df=lab_test, customer_df=customer)

#     # RETURN DATA
#     data = dict(
#         affiliate_id                = user_data['affiliate_id'],
#         affiliate_list              = affiliate_list,
#         current_month               = f"{current_month.month_name()} {current_month.year}",
#         customer                    = dict(previous_6_months_customer=customer_previous_6_month, previous_month=customer_previous_cus, all=customer_all_cus),
#         consent                     = dict(previous_month=consent_previous_month_consent, all=consent_all_consent),
#         lab_test                    = dict(previous_month=previous_lab_test, all=all_lab_test),
#         order_status                = funnel_data,
#         success_status              = sunbursh_data,
#         test_packages               = treemap,
#         time_series                 = dict(all_test_packs=time_series_all_test_packs, each_test_packs=time_series.to_dict("list"))
#     )

#     return data