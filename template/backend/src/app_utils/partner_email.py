from django.contrib.auth import get_user_model

from app_utils.read_file_singleton import PartnerEmailTemplate

import logging

User = get_user_model()

def get_email_content(email_id, data):
    try:
        # declare singleton object to read email template.
        singleton_obj = PartnerEmailTemplate.getInstance()
        content_email_row = singleton_obj.get_email_series(email_id)
        save_to_db = 'd7'

        # TODO: implement content creation here.

    except Exception as e:
        logging.exception(f'Error at get_email_content(): {e}')
        raise e

    return content_email_row