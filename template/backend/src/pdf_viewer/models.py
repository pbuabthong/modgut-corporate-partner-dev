from django.db import models
from mykits.models import lab_test
secret_key = (
        ('1','This is a Key!!!'),
        ('2','This is a Key$$$'),
        ('3','This is a Key???'),
        ('4','This is a Key@@@'),
        ('5','This is a Key***'),
    )
class pdf_report(models.Model):
    hash_path = models.CharField(max_length=32, null=True)
    real_path = models.CharField(max_length=100, null=True)
    hash_path_on_partner = models.CharField(max_length=32, null=True)
    real_path_on_partner = models.CharField(max_length=100, null=True)
    key = models.CharField(max_length=1, choices=secret_key)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    lab_test = models.ForeignKey(lab_test, on_delete=models.CASCADE, null=True)
    protected_pwd = models.CharField(max_length=1, null=True)