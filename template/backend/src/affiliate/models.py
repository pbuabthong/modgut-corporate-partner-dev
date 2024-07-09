from django.db import models
from partner.models import partner


# Create your models here.
class affiliate(models.Model):

    TYPE_OF_AFFILIATES = [
        ("Hospital", "โรงพยาบาล"),
        ("Clinic", "คลินิก"),
        ("Wellness Center", "ศูนย์สุขภาพ"),
        ("Laboratory", "ห้องปฏิบัติการ"),
    ]

    id = models.CharField(max_length=70, primary_key=True)
    partner = models.ForeignKey(partner, on_delete=models.CASCADE)
    name_en = models.CharField(max_length=256, unique=True)
    name_th = models.CharField(max_length=256, unique=True)
    location = models.CharField(max_length=256, null=True)
    primary_email = models.CharField(max_length=256)
    type = models.CharField(max_length=30, choices=TYPE_OF_AFFILIATES)
    max_site_admin = models.IntegerField()
    max_doctor = models.IntegerField()
    max_nurse = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=False)


class affiliate_customer(models.Model):
    customer_id = models.IntegerField()
    affiliate = models.ForeignKey(affiliate, on_delete=models.CASCADE, null=True)
    hn = models.CharField(max_length=32)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
