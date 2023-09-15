from django.db import models
from user_profile.models import custom_user
# Create your models here.
class lab_test(models.Model):
    custom_user = models.ForeignKey(custom_user, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
