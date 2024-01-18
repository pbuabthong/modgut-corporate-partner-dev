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
    
def test_send_email_corp(url, destination):
    try:
        content = get_email_content(email_id=1, data=None)
        subject = content['th_subject'].values[0]
        body = content['th_msg'].values[0] + '\n' + url
        send = app.send_task("celery_worker.task.test_send_email", kwargs={'recipient_email': destination, 'subject': subject, 'body': body})
        # print("-----------------------", send.get())
        # print("-----------------------", app.AsyncResult(send).celery_taskmeta_result)

    except Exception as e:
        raise e