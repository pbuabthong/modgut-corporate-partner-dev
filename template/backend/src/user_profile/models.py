from django.db import models
from user_account.models import customer
import json

CONTACT_CHANNEL_CHOICES = (
    ('email', 'Email'),
    ('sms', 'SMS'),
    ('both', 'Both')
)

TITLE_NAME_CHOICES = (
    ('Mr.','นาย'),
    ('Mrs.','นาง'),
    ('Ms.','นางสาว'),
    ('Master','เด็กชาย'),
    ('Miss','เด็กหญิง')
)

SENDER_SYSTEM_CHOICES = (
    ('s1_portal',   'S1 Portal'),
    ('s2_partner',  'S2 Partner'),
    ('lab',         'Lab'),
    ('office',      'Back-Office'),
    ('client',      'Client'),
    ('cron',        'Cron'),
    ('research',    'Research')
)


def get_default_last_update():
    return {
        "username": [None],
        "email": [None],
        "mobile": [None]
    }

def get_default_underlying_diseases():
    f = open('./assets/underlying-diseases.json', 'r')
    data = json.load(f)
    f.close()
    return data

def get_default_abnormalities():
    f = open('./assets/abnormalities.json', 'r')
    data = json.load(f)
    f.close()
    return data

class role(models.Model):
    role_name = models.CharField(max_length=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class custom_user(models.Model):
    user_id = models.OneToOneField(customer,on_delete=models.CASCADE)
    role_id = models.ForeignKey(role,on_delete=models.CASCADE)
    title = models.CharField(max_length=15,null=True, choices=TITLE_NAME_CHOICES)
    first_name = models.CharField(max_length=50,null=True)
    middle_name = models.CharField(max_length=50,null=True)
    last_name = models.CharField(max_length=50,null=True)
    dob = models.DateField(null=True)
    age_at_reg = models.IntegerField(null=True)
    identification_card_number = models.CharField(max_length=20,null=True)
    gender = models.CharField(max_length=6,null=True)
    religion = models.CharField(max_length=30,null=True)
    bmi = models.FloatField(null=True)
    weight = models.FloatField(null=True)
    height = models.FloatField(null=True)
    inter_call_code = models.CharField(max_length=30,null=True)
    mobile = models.CharField(max_length=15,null=True)
    gmail = models.CharField(max_length=254,null=True)
    gmail_token = models.CharField(max_length=128,null=True)
    fb = models.CharField(max_length=254,null=True)
    fb_token = models.CharField(max_length=128,null=True)
    line_app_id = models.CharField(max_length=128, null=True)
    nationality = models.CharField(max_length=15,null=True)
    pref_lang = models.CharField(max_length=15,null=True)
    notify_lang = models.CharField(max_length=15,null=True)
    # Health Information
    have_underlying_disease = models.BooleanField(default=False, null=True)
    have_abnormality = models.BooleanField(default=False, null=True)
    underlying_diseases = models.JSONField(default=get_default_underlying_diseases)
    other_underlying_diseases = models.TextField(default=None, null=True)
    abnormalities = models.JSONField(default=get_default_abnormalities)
    other_abnormalities = models.TextField(default=None, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        unique_together = ('first_name', 'middle_name', 'last_name')

class account_setting(models.Model):
    account_user = models.ForeignKey(customer, on_delete=models.CASCADE, null=True)
    not_show_calendar_instruct = models.BooleanField(default=False)
    default_contact_channel = models.CharField(max_length=5, choices=CONTACT_CHANNEL_CHOICES, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # Seen consent flag
    seen_consent_modgut = models.BooleanField(default=False)
    seen_consent_other = models.BooleanField(default=False)
    # Accept consent flag
    accept_consent_2_1 = models.BooleanField(default=None, null=True)
    accept_consent_2_2_1 = models.BooleanField(default=None, null=True)
    accept_consent_2_2_2 = models.BooleanField(default=None, null=True)
    accept_consent_2_2_3 = models.BooleanField(default=None, null=True)
    accept_consent_3 = models.BooleanField(default=None, null=True)
    # History update (email, username, account_mobile)
    is_market_noti_subscribed = models.BooleanField(default=True,null=True)
    last_updates = models.JSONField(default=get_default_last_update, null=True)

class address(models.Model):
    custom_user_id = models.ForeignKey(custom_user,on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    sub_district = models.CharField(max_length=50,null=True)
    district = models.CharField(max_length=50,null=True)
    province = models.CharField(max_length=50,null=True)
    country = models.CharField(max_length=50)
    zip_code = models.CharField(max_length=15)
    city = models.CharField(max_length=30,null=True)
    county = models.CharField(max_length=30,null=True)
    loc_state = models.CharField(max_length=30,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class client_notification_log(models.Model):
    custom_user = models.ForeignKey(custom_user, on_delete=models.CASCADE, null=True)
    template_id = models.IntegerField(null=True)
    sent_from = models.CharField(max_length=255)
    to = models.CharField(max_length=255)
    subject = models.CharField(max_length=1000, null=True)
    msg_body = models.TextField()
    channel = models.CharField(max_length=5, choices=CONTACT_CHANNEL_CHOICES, null=True)
    sender_system = models.CharField(max_length=15, choices=SENDER_SYSTEM_CHOICES, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class client_notification_failed_log(models.Model):
    custom_user = models.ForeignKey(custom_user, on_delete=models.CASCADE, null=True)
    template_id = models.IntegerField(null=True)
    sent_from = models.CharField(max_length=255)
    to = models.CharField(max_length=255)
    subject = models.CharField(max_length=1000, null=True)
    msg_body = models.TextField()
    channel = models.CharField(max_length=5, choices=CONTACT_CHANNEL_CHOICES, null=True)
    err_msg = models.TextField()
    allow_office_resend = models.BooleanField(default=True)
    remark = models.CharField(max_length=100, null=True)
    sender_system = models.CharField(max_length=15, choices=SENDER_SYSTEM_CHOICES, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def check_allow_office_resend(self, type):
        system_allow_resend = [
            'Received to Lab', 'Successful Report', 'Closed w Send Replc', 
            'Closed with Refund', 'CF: Closed w Unsuccess', 'Canceled', 
            'Inform password changed', 'Inform email changed', 'Inform username changed', 
            'Inform mobile number changed'
        ]
        if type in system_allow_resend:
            return True
        return False