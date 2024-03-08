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

def test_send_sms_corp(email_id, affiliate_name, url, destination):
    try:
        # create shorten url
        shorten_url = Urls().create_db_url(url)
        shorten_url = f"http://localhost:8000/api/tiny_url{shorten_url}/"

        # get email template
        content = get_email_content(email_id=email_id, data=None)
        subject = content['th_subject'].values[0].format(affiliate_name)
        body    = content['th_sms'].values[0].format(affiliate_name, shorten_url)

        # load sender info
        sender_name     = settings.OTP_SMS_SENDER
        api_secret_key  = f"{settings.OTP_SMS_API_KEY}:{settings.OTP_SMS_SECRET_KEY}"

        # setup header
        message_bytes   = api_secret_key.encode("ascii")
        base64_bytes    = base64.b64encode(message_bytes)
        base64_message  = base64_bytes.decode("ascii")
        headers         = {"Accept": "application/json", "Content-Type": "application/x-www-form-urlencoded", "Authorization": f"Basic {base64_message}"}

        # setup payload
        payload = f"force=corporate&sender={sender_name}&message={urllib.parse.quote_plus(body)}&msisdn={destination}"

        # # send sms
        # task_name       = "celery_worker.task.test_send_sms"
        # queue_name      = "send_message_queue"
        # send_to_queue   = app.send_task(task_name, queue=queue_name, kwargs={'recipient_phone_number': destination, 'headers': headers, 'body': payload})

        # send email
        task_name   = "celery_worker.task.test_send_email"
        queue_name  = "send_message_queue"
        send_to_queue = app.send_task(task_name, queue=queue_name, kwargs={'recipient_email': 'filmbuachoom@gmail.com', 'subject': subject, 'body': body})

        print(f">>>>>>> shorten_url: {shorten_url}") 
        print(f">>>>> send_to_queue: {send_to_queue}")

    except Exception as e:
        raise e
    
    # short IP:8000/key
    # real http://localhost:8080/consent/give/MjEzMA/c35xr9-95f3aa33403aba9a8c786df2e7d62166/d2VlcmF2YXQuYkB0aGFpYmlvZ2VuaXguY29t/cGFydG5lcl9lbWFpbA/VEJJX1UwMTE/Q0ZSQ1NWOVZNREV4QjlSU05ldHNHbkJyeUcyUnVpTQ