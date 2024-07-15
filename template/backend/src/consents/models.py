from django.db import models
from django.conf import settings

from user_account.models import customer

# Create your models here.
SECRET_KEY = (
    ("1", "This is a Key!!!"),
    ("2", "This is a Key$$$"),
    ("3", "This is a Key???"),
)

CONSENT_METHOD = (
    ("client_app", "client_app"),
    ("partner_sms", "partner_sms"),
    ("partner_email", "partner_email"),
    ("partner_paper", "partner_paper"),
)

CONSENT_TYPE = (("adult", "adult"), ("minor", "minor"))


class consent(models.Model):
    hash_path = models.CharField(max_length=32, null=True)
    real_path = models.CharField(max_length=100, null=True)
    key = models.CharField(max_length=1, choices=SECRET_KEY)
    status = models.CharField(max_length=10, null=True)
    version = models.CharField(max_length=10)
    user = models.ForeignKey(customer, on_delete=models.CASCADE)
    consent_date = models.DateField(null=True)
    signature_code = models.CharField(max_length=100, null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
    withdrawn_at = models.DateTimeField(null=True)
    protected_pwd = models.CharField(max_length=1, null=True)

    consent_method = models.CharField(
        max_length=15, choices=CONSENT_METHOD, default="client_app"
    )
    consent_provider = models.ForeignKey(
        customer, on_delete=models.CASCADE, related_name="consenter", null=True
    )  # The consenter (consent from who)
    consent_type = models.CharField(max_length=15, choices=CONSENT_TYPE, null=True)

    consent_destination = models.CharField(
        max_length=254, null=True
    )  # At Partner Sys: which email/mobile number do we sent consent to customer
    consent_requester = models.CharField(max_length=24, null=True)

    withdrawal_method = models.CharField(max_length=15, choices=CONSENT_TYPE, null=True)
    withdrawal_destination = models.CharField(max_length=254, null=True)
    withdrawal_requester = models.CharField(max_length=24, null=True)
