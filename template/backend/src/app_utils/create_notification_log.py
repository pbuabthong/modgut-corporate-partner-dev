import pandas as pd

from django.conf import settings
from django.forms.models import model_to_dict
from user_profile.models import client_notification_failed_log

def map_template_id_to_id(template_id, pref_lang):
    template_df     = pd.read_csv(settings.EMAIL_PARTNER_TEMPLATE_V2_FILE, usecols=['Mail No', 'Focused Subject (TH)', 'Focused Subject (EN)'])
    query_condition = template_df["Mail No"] == template_id
    index_positions = template_df[query_condition].index[0]
    focus_subject   = template_df[query_condition][f"Focused Subject ({pref_lang.upper()})"].values[0]
    return index_positions, focus_subject

def create_client_noti_fail_log(template_id, custom_user_obj, sent_from, dest, channel, pref_lang):
    temp_id, focus_subject = map_template_id_to_id(template_id, pref_lang)
    noti_log = client_notification_failed_log(  
        template_id         = temp_id,
        custom_user         = custom_user_obj,
        sent_from           = sent_from, # Email, SMS sender name
        to                  = dest,
        subject             = focus_subject,
        msg_body            = "",
        channel             = channel,
        err_msg             = "Can't connect to RabbitMQ",
        allow_office_resend = False,
        remark              = "Error at RabbitMQ",
        sender_system       = "s2_partner"
    )
    noti_log.save()

    # change obj type to dict for pass as parameter to RabbitMQ and Celery
    noti_log_dict               = model_to_dict(noti_log, fields=['id'])
    noti_log_dict['noti_id']    = noti_log_dict.pop('id')
    return noti_log_dict