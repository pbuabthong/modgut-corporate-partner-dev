from django.db import models
# Create your models here.

class test_order(models.Model):

    class Meta:
        managed = False

    order_id = models.CharField(max_length=20 ,primary_key=True)
    test_kit_code = models.CharField(max_length=19)
    received_date = models.DateTimeField(auto_now_add=True)
    send_report2client_date = models.DateField(null=True)
    show_report2client_date = models.DateField(null=True)
    mg_status = models.CharField(max_length=24)
    gsc_cust_id = models.CharField(max_length=8, null=True)
    lab_test_id = models.IntegerField()
    receive2lab_by =  models.CharField(max_length=300)
    test_package = models.CharField(max_length=3, null=True)
    gsc_status = models.CharField(max_length=24)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    see_doctor_datetime = models.DateTimeField(null=True)