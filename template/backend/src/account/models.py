from django.db import models

from django.contrib.auth.models import AbstractUser, BaseUserManager, Group
from partner.models import partner
from affiliate.models import affiliate


CONTACT_CHANNEL_CHOICES = (
    ('email', 'Email'),
    ('sms', 'SMS'),
    ('both', 'Both')
)

SENDER_SYSTEM_CHOICES = (
    ('s1_portal',   's1_portal'),
    ('s2_partner',  's2_partner'),
    ('lab',         'lab'),
    ('office',      'office')
)

class display_role(models.Model):
    partner = models.ForeignKey(partner, on_delete=models.CASCADE)
    role =  models.ForeignKey(Group, on_delete=models.CASCADE, related_name='staff_roles_display_role')
    name = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deletable = models.BooleanField(default=False)

# User >>> Staff
class User(AbstractUser):
    id=models.CharField(max_length=24, primary_key=True)
    first_name = models.CharField('first name', max_length=150, blank=True)
    middle_name = models.CharField('middle name', max_length=150, blank=True, null=True)
    last_name = models.CharField('last name', max_length=150, blank=True)
    email = models.EmailField('email', null=True, unique=True)
    inter_call_code = models.CharField(max_length=30,null=True)
    account_mobile = models.CharField('account mobile', max_length=15, null=True, unique=True)
    partner =  models.ForeignKey(partner, null=True, on_delete=models.CASCADE)
    affiliate =  models.ForeignKey(affiliate, null=True, on_delete=models.CASCADE)
    belong_admin_unit = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def get_all_permissions(self):
        """
        Override Django's default permission system
        """
        perms = user_display_role.objects.filter(user=self).values_list('display_role__role__permissions__codename', flat=True)
        return perms

class user_display_role(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    display_role = models.ForeignKey(display_role, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class UserManager(BaseUserManager):
    pass

class login_tx(models.Model):
    account = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    login_at = models.DateTimeField(auto_now_add=True, null=True)
    ip = models.CharField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

class partner_notification_log(models.Model):
    template_id = models.CharField(max_length=255, null=True)
    partner  = models.ForeignKey(partner, null=True, on_delete=models.CASCADE)
    sent_from = models.CharField(max_length=255)
    to = models.CharField(max_length=255)
    subject = models.CharField(max_length=255, null=True)
    msg_body = models.TextField()
    channel = models.CharField(max_length=5, choices=CONTACT_CHANNEL_CHOICES, null=True)
    sender_system = models.CharField(max_length=15, choices=SENDER_SYSTEM_CHOICES, null=True)
    sender = models.CharField(max_length=255, null=True)
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    client_receiver = models.IntegerField(null=True) # custom_user_id
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class partner_notification_failed_log(models.Model):
    template_id = models.CharField(max_length=255, null=True)
    partner  = models.ForeignKey(partner, null=True, on_delete=models.CASCADE)
    sent_from = models.CharField(max_length=255)
    to = models.CharField(max_length=255)
    subject = models.CharField(max_length=255, null=True)
    msg_body = models.TextField()
    err_msg = models.CharField(max_length=255, null=True)
    allow_office_resend = models.BooleanField(default=False)
    remark = models.CharField(max_length=100, null=True)
    channel = models.CharField(max_length=5, choices=CONTACT_CHANNEL_CHOICES, null=True)
    sender_system = models.CharField(max_length=15, choices=SENDER_SYSTEM_CHOICES, null=True)
    sender = models.CharField(max_length=255, null=True)
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    client_receiver = models.IntegerField(null=True) # custom_user_id
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    