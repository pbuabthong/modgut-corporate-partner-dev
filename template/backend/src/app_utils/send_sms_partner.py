from django.conf import settings

from app_utils.tasks import app
from app_utils.partner_sms import get_sms_content
from app_utils.partner_email import get_email_content
from tiny_url.models import Urls

import logging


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

# send sms task to queue
def send_sms_corp(mail_template_no, recipient, pref_lang, sender_id, destination, **kwargs):

    # defind celery task
    task_name       = "celery_worker.task.celery_send_sms"
    queue_name      = "send_message_queue"
    
    # prepare sending parameters
    kwargs.update({'mail_template_no':mail_template_no, 'recipient':recipient, 'pref_lang':pref_lang, 'sender_id':sender_id, 'destination':destination})

    try:
        if not( mail_template_no in ["G2-3", "G2-4", "G2-7", "G2-8", "G2-9"] ):
            # create shorten url
            new_url         = Urls()
            new_url.create_db_url(url=kwargs['url'])
            kwargs['url']   = f'{settings.TINY_DOMAIN_NAME_URL}/{new_url.key}'

        # send sms
        app.send_task(task_name, queue=queue_name, kwargs=kwargs)
        logging.info(f"Successfully delivered message {mail_template_no} (SMS) to queue.")

    except Exception as e:
        raise str(e)