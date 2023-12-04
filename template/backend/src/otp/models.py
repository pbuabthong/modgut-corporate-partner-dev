from django.conf import settings
from django.db import models
from django.utils import timezone

from app_utils.send_email_partner import send_email_research
from app_utils.send_sms_partner import send_sms_research
from app_utils.error import SmsError, ContentSmsError

from os import urandom
from datetime import timedelta

import random, string, logging

CHANNEL_CHOICES = (
    ('mobile', 'Mobile'),
    ('email', 'Email'),
    ('both', 'Both'),
)

TYPE_CHOICES = (
    ('login-mobile','Login Mobile'),
    ('login-email','Login Email'),
)

def random_number_token(length=6):
    """Generate a random number token"""
    rand = random.SystemRandom()
    digits = rand.choices(string.digits, k=length)
    return ''.join(digits)

def random_hex(length=10):
    """Generate a random hex string"""
    return urandom(length).hex()

def random_ref_code():
    """Generate a random reference code"""
    return random_hex(2).upper()

class OtpToken(models.Model):

    otp_token = models.CharField(max_length=6)
    ref_code = models.CharField(max_length=4)
    dest = models.CharField(max_length=255)
    channel = models.CharField(max_length=10, choices=CHANNEL_CHOICES)
    requestor_ip = models.CharField(max_length=40)
    type = models.CharField(max_length=15, choices=TYPE_CHOICES)
    valid_until = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def generate_otp_token(self, length=6, valid_secs=300):
        # Invalidate previous token
        old_token = OtpToken.objects.exclude(id=self.id).filter(channel=self.channel, dest=self.dest)
        for token in old_token:
            token.invalidate()

        self.otp_token = random_number_token(length)
        self.ref_code = random_ref_code()
        self.valid_until = timezone.now() + timedelta(seconds=valid_secs)
        self.save()

    def invalidate(self):
        _now = timezone.now()
        if self.valid_until > _now:
            self.valid_until = _now
            self.save()

    def verify_otp_token(self, otp_token):
        _now = timezone.now()
        if (self.otp_token is not None) and (self.otp_token == otp_token) and (self.valid_until > _now):
            self.valid_until = _now
            self.save()
            return True
        else:
            return False

    def send_otp(self, email_id, data=[]):
        self.generate_otp_token(valid_secs=settings.OTP_SMS_TOKEN_VALIDITY)

        if self.channel == 'mobile':
            if email_id == 5:
                dest = data[0]
                fk_obj = data[1] # fk_obj is obj of researcher or obj of custom_user
                pref_lang = data[2]
                otp = data[3]
                tran_data = [dest, fk_obj, pref_lang, otp.otp_token, otp.ref_code]
            
            else:
                dest = data[0]
                fk_obj = data[1] # fk_obj is obj of researcher or obj of custom_user
                otp = data[2]
                tran_data = [dest, fk_obj, otp.otp_token, otp.ref_code]

            try:
                send_sms_research(email_id, tran_data)

            except (SmsError, ContentSmsError) as error:
                if type(error) == SmsError:
                    logging.error(f"send sms failed: {str(error)}")
                else:
                    logging.error(f"create content sms failed: {str(error)}")

                raise Exception(f"Error at send_otp() with channel sms: \n{error}")

        elif self.channel == 'email':
            # Channel is email
            try:
                if email_id == 5:
                    email = data[0]
                    fk_obj = data[1] # fk_obj is obj of researcher or obj of custom_user
                    pref_lang = data[2]
                    otp = data[3]

                    send_email_research(email_id, [email, fk_obj, pref_lang, otp.otp_token, otp.ref_code, otp.created_at])

                else:
                    email = data[0]
                    fk_obj = data[1] # fk_obj is obj of researcher or obj of custom_user
                    otp = data[2]

                    send_email_research(email_id, [email, fk_obj, otp.otp_token, otp.ref_code, otp.created_at])

            except Exception as error:
                raise Exception(f"Error at send_otp() with channel email: \n{error}")

        else:
            # channel is both
            try:
                value = data[0]
                fk_obj = data[1] # fk_obj is obj of researcher or obj of custom_user
                pref_lang = data[2]
                otp = data[3]

                email = value[0]
                account_mobile = value[1]
    
                send_email_research(email_id, [email, fk_obj, pref_lang, otp.otp_token, otp.ref_code, otp.created_at])
                send_sms_research(email_id, [account_mobile, fk_obj, pref_lang, otp.otp_token, otp.ref_code])

            except Exception as error:
                raise Exception(f"Error at send_otp() with channel both: \n{error}")
