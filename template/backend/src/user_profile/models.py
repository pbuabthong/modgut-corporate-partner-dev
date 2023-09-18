from django.db import models
from user_account.models import customer

class custom_user(models.Model):
    user_id = models.OneToOneField(customer,on_delete=models.CASCADE)
    identification_card_number = models.CharField(max_length=20,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)