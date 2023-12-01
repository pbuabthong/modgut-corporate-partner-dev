from django.conf import settings

from app_utils.tasks import app
from app_utils.partner_email import get_email_content

import requests

def send_email_research(email_id, data=[]):
    try:
        remark = 'Error at get_email_content()'
        content = get_email_content(email_id, data)
        remark = 'Error at rabbitMQ'
        # app.send_task("app_utils.tasks.celery_send_email", args=[content])

    except Exception as e:
        if remark == 'Error at rabbitMQ':
            # TODO: implement log here.
            pass
        payload = { 'status': remark, 'amount': 1 }
        # requests.post(f'{settings.PARTNER_S1_HOSTNAME}/api/notification/inform_email', data=payload)
        raise e
