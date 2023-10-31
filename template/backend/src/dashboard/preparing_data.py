# import libs
import json, os
import pandas as pd
import numpy as np
from datetime import datetime

# import variables
from mykits.models import STATUS_CHOICES

"""Preparing lab_test data"""
def count_successful_close_group(df):

    # define group
    group = ['Successful Report', 'Successful Report & To See Doctor', 'Consulted Doctor', 'Complete Order', 'Closed', 'Closed w Send Replc', 'Closed with Refund', 'Canceled']

    # copy dataframe and count rows of status
    successful_close_group = (
        df
        .copy()[['status']]
        .query(f"status in {group}")
        .groupby(by=['status'])
        .size()
        .reset_index(name='count_status')
    )

    # assign values for column task_group
    successful_close_group['task_group'] = successful_close_group.status.apply(lambda row: 'Closed' if (('Closed' in row) or ('Canceled' in row)) else 'Successful')

    # calculate percent for each group
    total_counts = successful_close_group.groupby('task_group')['count_status'].transform('sum')
    successful_close_group['percentage'] = (successful_close_group['count_status'] / total_counts) * 100
    successful_close_group = successful_close_group.sort_values(by=['percentage'], ascending=[False])

    return successful_close_group

def count_lab_test(current_month, df):
    # # query condition
    # if affiliate_id != "":
    #     df = df.query(f"affiliate_id=={affiliate_id}'")

    # status order
    status_order = {
        'Preparation'                       : 1,
        'Collected Sample'                  : 2,
        'Delivered'                         : 3,
        'Received to Lab'                   : 4,
        'In Process of Analysis'            : 5,

        # Problem
        'Make Offer and Inform Client to Collect New Sample'    : 6,
        'Wait to Collect New Sample'                            : 7,
        'Receive Payment and Place Replacement Order'           : 8,
        'Place Replacement Order'                               : 9,
        'Prepare Replacement'                                   : 10,

        # Successful or Closed
        'Successful or Closed'              : 11,
        'Successful Report'                 : 11,
        'Successful Report & To See Doctor' : 11,
        'Consulted Doctor'                  : 11,
        'Closed w Send Replc'               : 11,
        'Closed with Refund'                : 11,
        'Canceled'                          : 11, 
        'Complete Order'                    : 11
    }

    # status short
    status_short = {
        'Preparation'                       : 'Preparation',
        'Collected Sample'                  : 'Collected Sample',
        'Delivered'                         : 'Delivered',
        'Received to Lab'                   : 'Received to Lab',
        'In Process of Analysis'            : 'In Process of Analysis',

        # Problem
        'Make Offer and Inform Client to Collect New Sample'    : 'Make Offer and Inform Client',
        'Wait to Collect New Sample'                            : 'Wait to Collect New Sample',
        'Receive Payment and Place Replacement Order'           : 'Receive Payment',
        'Place Replacement Order'                               : 'Place Replacement Order',
        'Prepare Replacement'                                   : 'Prepare Replacement',

        # Successful or Closed
        'Successful or Closed'              : 'Successful or Closed'
    }

    # create dict status choices
    mapper_status = {i[0]: i[1] for i in STATUS_CHOICES}

    # map status new status group {'Successful or Closed': ['Successful Report', 'Successful Report & To See Doctor', 'Consulted Doctor', 'Closed', 'Closed w Send Replc', 'Closed w Refund', 'Canceled']}
    # group by lab_test status
    count_status = df.copy()
    count_status['status'] = count_status.status.apply(lambda row: "Successful or Closed" if (('Successful' in row) or ('Consulted' in row) or ('Complete' in row) or ('Closed' in row) or ('Canceled' in row)) else mapper_status[row])
    count_status = count_status.groupby(by=['status']).size().reset_index(name='count_status')

    # map status order
    count_status['status_order']  = count_status.status.map(status_order)

    # create count_status status short
    count_status['short'] = count_status.status.map(status_short)
    count_status = count_status.rename(columns={'status': 'full'})
    count_status = count_status.sort_values(by=['status_order'], ascending=[True]).drop(columns=['status_order']).to_dict('list')

    # re-shape count_status (dict)
    count_status = dict(
        status = dict(full = count_status['full'], short = count_status['short']),
        count_status = count_status['count_status']
    )

    # success and closed group
    successful_close_group = count_successful_close_group(df.copy()).to_dict('list')

    # count previous month lab_test
    previous_month_lab_test = (df.query(f"created_at < '{current_month}'").shape[0])

    return count_status, successful_close_group, previous_month_lab_test, df.shape[0]

def count_customer(current_time, current_month, df):

    # count customer
    previous_month_customer = df.query(f"date_joined < '{current_month}'").shape[0]
    all_customer            = df.shape[0]

    # previous 3 months
    if (current_time.month - 3) <= 0:
        start_query_date    = pd.to_datetime(datetime(current_time.year - 1, current_time.month - 3 + 12, 1), utc=True)
        end_query_date      = pd.to_datetime(datetime(current_time.year, current_time.month, 1), utc=True)

    else:
        start_query_date    = pd.to_datetime(datetime(current_time.year, current_time.month - 3, 1), utc=True)
        end_query_date      = pd.to_datetime(datetime(current_time.year, current_time.month, 1), utc=True)

    previous_3_month_customer                   = df.copy().query(f"date_joined >= '{start_query_date}' & date_joined < '{end_query_date}'")
    previous_3_month_customer['month']          = previous_3_month_customer.date_joined.dt.month
    previous_3_month_customer['year']           = previous_3_month_customer.date_joined.dt.year
    previous_3_month_customer['month-year']     = previous_3_month_customer.date_joined.dt.strftime('%b-%Y')

    previous_3_month_customer = (
        previous_3_month_customer
        .groupby(by=['month', 'year', 'month-year'])
        .size()
        .reset_index(name='count_customer')
        .sort_values(by=['month', 'year'], ascending=[True, True])
        .drop(columns=['month', 'year'])
        .to_dict('list')
    )

    return previous_3_month_customer, previous_month_customer, all_customer

def count_consent(current_month, df):
    # # query condition
    # if affiliate_id != "": df = df.query(f"affiliate=={affiliate_id}'")

    # count previous month consent
    previous_month_consent = (df.query(f"created_at < '{current_month}'").shape[0])
    return previous_month_consent, df.shape[0]

def group_affiliate_customer(df):
    pass

def mockup_treemap_data():
    # package
    n_affiliate = range(1, 21)
    data = dict(
        affiliate       = [f"affiliate_{i}" for i in n_affiliate],
        test_package    = [[f'P1', f'P2', f'P3', f'P4', f'P5', f'PX1', f'PX2', f'P3*', f'P1+', f'P2+'] for _ in n_affiliate],
        count_tube      = [
            [
                np.random.randint(0, 101), 
                np.random.randint(0, 101), 
                np.random.randint(0, 101), 
                np.random.randint(0, 101), 
                np.random.randint(0, 101), 
                np.random.randint(0, 101), 
                np.random.randint(0, 101), 
                np.random.randint(0, 101), 
                np.random.randint(0, 101), 
                np.random.randint(0, 101)
            ]
            for _ in n_affiliate
        ]
    )

    data = pd.DataFrame(data).explode(['test_package', 'count_tube'], ignore_index=True)

    count_test_package_tubes = data.groupby(by=['test_package'])['count_tube'].sum().reset_index()

    treemap_data = dict(
        test_package = ['total' for _ in range(count_test_package_tubes.shape[0] )] + [''],
        affiliate = count_test_package_tubes.test_package.tolist() + ['total'],
        count_tube = count_test_package_tubes.count_tube.tolist() + [count_test_package_tubes.count_tube.sum()]
    )

    treemap_data = pd.concat([data, pd.DataFrame(treemap_data)]).to_dict('list')

    return treemap_data, data.affiliate.unique().tolist()

def filtering(df, filter_val):
    query_condition = ""
    for key, val in filter_val.items():
        
        # if is admin
        if filter_val['belong_admin_unit']:

            if (key == 'belong_admin_unit') or (key == 'affiliate'):  continue

            # filter test packages in list
            elif key == 'test_package':
                # if belong_admin_unit is True + query total (all packages)
                if val == []:   continue

                # if belong_admin_unit is True, but test_package > 1. this func will return only first choice.
                else: query_condition += f"({key} in {[val[0]]})"

            else:   query_condition += f"({key}=='{val}')"

        else:

            if (key == 'belong_admin_unit'):  continue

            elif key == 'test_package': query_condition += f"({key} in {val})"

            else: query_condition += f"({key}=='{val}')"

        query_condition += ' & '

    # query with conditions
    print(query_condition)
    try:    filter_df = df.copy().query(query_condition)
    except: filter_df = df.copy().query(query_condition[:-3])
    return  filter_df

def mockup_time_series_data(user_data, filter_package):
    # user data (from request)
    user_data = dict(partner=f"Partner_{user_data['partner_id']}", affiliate=f"Affiliate_{user_data['affiliate_id']}", belong_admin_unit=user_data['belong_admin_unit'])
    user_data.update(filter_package)
    print(user_data)

    # load mockup data
    with open("./dashboard/mockup_time_series.json", 'r') as f:
        df = pd.DataFrame(json.load(f))
    df['date'] = pd.to_datetime(df.date, format="%Y-%m-%d")

    # filtering
    filter_df = filtering(df, user_data)
    
    # Checked is admin
    group_data = filter_df.copy()
    if user_data['belong_admin_unit'] and user_data['test_package'] == []:
        group_data = group_data.groupby(by=['date', 'partner', 'affiliate']).count_tube.sum().reset_index()
    
    else:
        group_data = group_data.groupby(by=['date', 'partner', 'affiliate', 'test_package']).count_tube.sum().reset_index()

    group_data['date'] = group_data['date'].astype(str)
    group_data = group_data.to_dict('list')

    return group_data