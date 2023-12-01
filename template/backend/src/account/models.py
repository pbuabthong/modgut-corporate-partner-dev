from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager, Group
from partner.models import partner
from affiliate.models import affiliate
# Create your models here.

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
    partner =  models.ForeignKey(partner, on_delete=models.CASCADE)
    affiliate =  models.ForeignKey(affiliate, null=True, on_delete=models.CASCADE)
    role =  models.ForeignKey(Group, on_delete=models.CASCADE, related_name='staff_roles_User')
    display_role =  models.ForeignKey(display_role, null=True, on_delete=models.CASCADE)
    belong_admin_unit = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

class UserManager(BaseUserManager):
    pass

class login_tx(models.Model):
    account = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    login_at = models.DateTimeField(auto_now_add=True, null=True)
    ip = models.CharField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
