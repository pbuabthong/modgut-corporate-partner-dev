from django.conf import settings
from django.template.loader import render_to_string

from app_utils.tasks import app
from app_utils.partner_email import get_email_content
from email.mime.image import MIMEImage

import requests, os, json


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
    
def test_send_email_corp(mail_template_no, recipient_email_list, pref_lang, **kwargs):
    """send email need these kwargs: {mail_template_no(str), recipient_email_list(list), pref_lang(str)} and other keys"""
    try: 
        # conbine data
        kwargs.update({'mail_template_no':mail_template_no, 'recipient_email_list':recipient_email_list, 'pref_lang':pref_lang})
        print(kwargs)

        # send email
        task_name       = "celery_worker.task.celery_send_email"
        queue_name      = "send_message_queue"
        send_to_queue   = app.send_task(task_name, queue=queue_name, kwargs=kwargs)
        print(send_to_queue)

    except Exception as e:
        raise e