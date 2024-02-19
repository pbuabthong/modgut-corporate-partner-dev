from django.conf import settings
from django.template.loader import render_to_string

from app_utils.tasks import app
from app_utils.partner_email import get_email_content
from email.mime.image import MIMEImage

import requests, os, json

def embed_image(file_name, title):
    path_file = os.path.join(settings.STATICFILES_DIRS[0], "asset/email_template/banner", file_name)
    banner_file = open(path_file, "rb")
    banner_image = MIMEImage(banner_file.read())
    banner_file.close()
    banner_image.add_header("Content-ID", "<{}>".format(file_name))
    banner_image.add_header('Content-Disposition', 'attachment', filename=title)
    return banner_image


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
    
def test_send_email_corp(email_id, affiliate_name, customer_name, url, destination):
    try:
        # get email template
        content = get_email_content(email_id=email_id, data=None)
        subject = content['th_subject'].values[0].format(affiliate_name)
        body = content['th_msg'].values[0].format(customer_name, affiliate_name, url)

        # render to string
        html_email_body = render_to_string('bootstrap_email.html', {'content': body.replace('\n', '<br>'),})

        # # add banner image   
        # banner_image = "1"
        banner_image = json.dumps(str(embed_image('Partner_Email-Banner.png', 'Modgut-Banner')))
        # line_image = embed_image('line.png', 'Line-Icon')
        # fb_image = embed_image('facebook.png', 'Facebook-Icon')
        # ig_image = embed_image('instagram.png', 'Instagram-Icon')

        print(">>>>>>>>>>>>>>>>>>>>", type(banner_image))

        # send email
        task_name   = "celery_worker.task.test_send_email"
        queue_name  = "send_message_queue"
        send_to_queue = app.send_task(task_name, queue=queue_name, kwargs={'recipient_email': destination, 'subject': subject, 'body': html_email_body, 'attach_imgs': banner_image})

        print(f">>>>>>> {send_to_queue}") 

    except Exception as e:
        raise e