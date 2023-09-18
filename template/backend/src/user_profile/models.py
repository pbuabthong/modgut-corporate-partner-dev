from django.db import models
from user_account.models import customer

TITLE_NAME_CHOICES = (
    ('Mr.','นาย'),
    ('Mrs.','นาง'),
    ('Ms.','นางสาว'),
    ('Master','เด็กชาย'),
    ('Miss','เด็กหญิง')
)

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
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        unique_together = ('first_name', 'middle_name', 'last_name')