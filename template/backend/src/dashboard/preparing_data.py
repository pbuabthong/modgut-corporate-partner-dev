# import libs
import pandas as pd
import numpy as np

# import variables
from mykits.models import STATUS_CHOICES

"""Preparing lab_test data"""
def count_successful_close_group(df):

    # define group
    group = ['Successful Report', 'Successful Report & To See Doctor', 'Consulted Doctor', 'Complete Order', 'Closed', 'Closed w Send Replc', 'Closed with Refund', 'Canceled']

    # copy dataframe and count rows of status
    successful_close_group = df.copy()[['status']].query(f"status in {group}").groupby(by=['status']).size().reset_index(name='count_status')
    successful_close_group['task_group'] = successful_close_group.status.apply(lambda row: 'Closed' if (('Closed' in row) or ('Canceled' in row)) else 'Successful')

    # calculate percent for each group
    total_counts = successful_close_group.groupby('task_group')['count_status'].transform('sum')
    successful_close_group['percentage'] = (successful_close_group['count_status'] / total_counts) * 100
    successful_close_group = successful_close_group.sort_values(by=['percentage'], ascending=[False])

    # map color
    successful  = [f'rgb(0,200,{i * 50})' for i in range(successful_close_group.shape[0])]
    closed      = [f'rgb(225,{i * 50},0)' for i in range(successful_close_group.shape[0])]

    successful_close_group['color'] = successful_close_group.status.apply(lambda x: closed.pop(0) if ('Closed' in x) or ('Canceled' in x) else successful.pop(0))

    return successful_close_group

def count_lab_test(current_month, df, affiliate_id):
    # query condition
    if affiliate_id != "":
        df = df.query(f"affiliate_id=={affiliate_id}'")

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

    # create dict status choices
    mapper_status = {i[0]: i[1] for i in STATUS_CHOICES}

    # map status new status group {'Successful or Closed': ['Successful Report', 'Successful Report & To See Doctor', 'Consulted Doctor', 'Closed', 'Closed w Send Replc', 'Closed w Refund', 'Canceled']}
    # group by lab_test status
    count_status = df.copy()
    count_status['status'] = count_status.status.apply(lambda row: "Successful or Closed" if (('Successful' in row) or ('Consulted' in row) or ('Complete' in row) or ('Closed' in row) or ('Canceled' in row)) else mapper_status[row])
    count_status = count_status.groupby(by=['status']).size().reset_index(name='count_status')
    count_status['status_order']  = count_status.status.map(status_order)
    count_status = count_status.sort_values(by=['status_order'], ascending=[True]).drop(columns=['status_order']).to_dict('list')

    # success and closed group
    successful_close_group = count_successful_close_group(df.copy()).to_dict('list')

    # count previous month lab_test
    previous_month_lab_test = (df.query(f"created_at < '{current_month}'").shape[0])

    return count_status, successful_close_group, previous_month_lab_test, df.shape[0]

def count_customer(current_month, df, affiliate_id):
    # query condition
    if affiliate_id != "": df = df.query(f"affiliate=={affiliate_id}'")

    # count customer
    previous_month_customer = df.query(f"date_joined < '{current_month}'").shape[0]
    all_customer            = df.shape[0]

    return previous_month_customer, all_customer

def count_consent(current_month, df, affiliate_id):
     # query condition
    if affiliate_id != "": df = df.query(f"affiliate=={affiliate_id}'")

    # count previous month consent
    previous_month_consent = (df.query(f"created_at < '{current_month}'").shape[0])
    return previous_month_consent, df.shape[0]

def group_affiliate_customer(df):
    pass

def mockup_treemap_data():
    # package
    n_affiliate = range(1,11)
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

    count_affiliate_tubes = data.groupby(by=['affiliate'])['count_tube'].sum().reset_index()

    treemap_data = dict(
        affiliate = ['total' for _ in range(count_affiliate_tubes.shape[0] )] + [''],
        test_package = count_affiliate_tubes.affiliate.tolist() + ['total'],
        count_tube = count_affiliate_tubes.count_tube.tolist() + [count_affiliate_tubes.count_tube.sum()]
    )

    treemap_data = pd.concat([data, pd.DataFrame(treemap_data)]).to_dict('list')
    return treemap_data