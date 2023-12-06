from django.conf import settings

from app_utils.read_file_singleton import PartnerEmailTemplate

import logging

def get_sms_content(email_id, data):
    try:
        # declare singleton object to read email template.
        singleton_obj = PartnerEmailTemplate.getInstance()
        content_email_row = singleton_obj.get_email_series(email_id)
        sender_name = settings.SMS_SENDER
        save_to_db = 'd7'

        # TODO: implement content creation here.

    except Exception as e:
        logging.exception(f'Error at get_sms_content(): {e}')
        raise e
