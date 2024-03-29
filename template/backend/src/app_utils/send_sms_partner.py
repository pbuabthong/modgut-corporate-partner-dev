from django.conf import settings

from app_utils.tasks import app
from app_utils.partner_sms import get_sms_content
from app_utils.partner_email import get_email_content
from tiny_url.models import Urls

import requests, base64, urllib.parse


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

def send_sms_corp(mail_template_no, pref_lang, affiliate_name, url, noti_fail_log_id, destination):
    try:
        # create shorten url
        shorten_url = Urls().create_db_url(url)
        shorten_url = f"http://{settings.ALLOWED_HOSTS[-1]}:8000/api/tiny_url{shorten_url}/"


        # send sms
        task_name       = "celery_worker.task.celery_send_sms"
        queue_name      = "send_message_queue"
        parameters      = {'mail_template_no':mail_template_no, 'pref_lang':pref_lang, 'affiliate_name':affiliate_name, 'shorten_url':shorten_url, 'noti_fail_log_id':noti_fail_log_id, 'destination':destination}
        send_to_queue   = app.send_task(task_name, queue=queue_name, kwargs=parameters)
        print(send_to_queue)


    except Exception as e:
        raise e
    
    # short IP:8000/key
    # real http://localhost:8080/consent/give/MjEzMA/c35xr9-95f3aa33403aba9a8c786df2e7d62166/d2VlcmF2YXQuYkB0aGFpYmlvZ2VuaXguY29t/cGFydG5lcl9lbWFpbA/VEJJX1UwMTE/Q0ZSQ1NWOVZNREV4QjlSU05ldHNHbkJyeUcyUnVpTQ