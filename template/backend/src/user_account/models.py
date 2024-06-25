from django.db import models

CREATE_ACC_CHOICES = [
    ('client', 'client system'),
    ('research', 'research system'),
    ('partner', 'partner system'),
]

STATUS_CHOICES = [
    ('active', 'Active'),
    ('inactive', 'Inactive'),
]

class customer(models.Model):
    class Meta:
        db_table = "account_user"
        managed = False

    email = models.EmailField(null=True, max_length=254, verbose_name='email address')
    password = models.CharField(max_length=128)
    is_superuser = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_tac_accepted = models.BooleanField(default=False)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True)
    first_name = models.CharField('first_name', max_length=150, blank=True)
    middle_name = models.CharField('middle_name', max_length=150, blank=True)
    last_name = models.CharField('last_name', max_length=150, blank=True)
    username = models.CharField('username', max_length=150, blank=True)
    relation = models.CharField('relation', max_length=150, blank=True)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField('date_joined')
    is_email_verified = models.BooleanField(default=False)
    account_mobile = models.CharField('account mobile', max_length=15, null=True)
    is_account_mobile_verified = models.BooleanField('account mobile verified',default=False)
    system_created_acc = models.CharField(max_length=10, choices=CREATE_ACC_CHOICES, default='client')
    allow_edit_by_third_party = models.BooleanField(default=False, null=True)


class parental_history(models.Model):
    class Meta:
        db_table = "user_profile_parental_history"
        managed = False
    parent = models.ForeignKey(customer, on_delete=models.CASCADE, related_name='parent_histories')
    child = models.ForeignKey(customer, on_delete=models.CASCADE, related_name='child_histories')
    relation = models.CharField('relation', max_length=150, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    recent_active_at = models.DateTimeField(null=True, blank=True)
    recent_deactive_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)