from django.db import models
from user_account.models import customer

class custom_user(models.Model):
    user_id = models.OneToOneField(customer,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)