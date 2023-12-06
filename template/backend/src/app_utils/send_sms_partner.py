from django.conf import settings

from app_utils.tasks import app
from app_utils.partner_sms import get_sms_content

import requests

def send_sms_research(email_id, data=[]):
    try:
        remark = 'Error at get_sms_content()'
        sms_obj = get_sms_content(email_id, data) # get content of sms
        remark = 'Error at rabbitMQ'
        # app.send_task("app_utils.tasks.celery_send_sms", args=[sms_obj])
        
    except Exception as error:
        if remark == 'Error at rabbitMQ':
            # TODO: implement log here.
            pass
        payload = { 'status': remark, 'amount': 1 }
        # requests.post(f'{settings.PARTNER_S1_HOSTNAME}/api/notification/inform_sms', data=payload)
        raise error
