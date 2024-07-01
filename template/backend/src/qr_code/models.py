from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

MINOR_PACKAGES = ['P4', 'P5']

ALLOW_PACKAGES = [ 'P2', 'P3', 'PX1', 'P4' ]

PACKAGE_CHOICES = (
    ("P1",  "Gut Health"),
    ("P2",  "Total Health"),
    ("P3",  "Total Health Plus"),
    ("P4",  "Kid's Total Health"),
    ("P5",  "Young Gut"),
    ("PX1", "Absolute Health"),
    ("PX2", "Premium Absolute Health"),
    ("P3*", "Total Health Plus Other Doctor"),
    ("P1+", "Gut Health Plus Doctor"),
    ("P2+", "Total Health Plus Doctor"),
)

STATUS_LIST = (
    ('NEW','New'),
    ('REG','Registered'),
    ('LOS','Lost on Delivery'),
    ('RPL','Replaced'),
    ('CXL','Canceled or Lost'),
)

class batch(models.Model):
    batch_id = models.CharField(max_length=22,default="")
    created_at = models.DateTimeField(auto_now_add=True,null=True)
    updated_at = models.DateTimeField(auto_now=True,null=True)
    created_by = models.ForeignKey(User, null=True ,on_delete=models.SET_NULL)
    exp_date = models.DateField(null=True)

class qr_table(models.Model):
    id = models.CharField(max_length=16,primary_key=True)
    batch_id = models.ForeignKey(batch,on_delete=models.CASCADE,null=False,default="")
    hash_code = models.CharField(max_length=19, null=True)
    status = models.CharField(max_length=3, choices=STATUS_LIST, null=True, default='NEW')
    test_package = models.CharField(max_length=3,  choices=PACKAGE_CHOICES,  null=True)
    last_sample_collect_allow_date = models.DateField(null=True)
    key = models.CharField(max_length=1)
    url = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
    registered_custom_user_id = models.IntegerField(null=True)
    registered_at = models.DateTimeField(null=True)
    as_replacement_of = models.ForeignKey('self', on_delete=models.CASCADE, null=True)
    
class master_qr_table(models.Model):
    class Meta:
        unique_together = ["business", "distributor", "package"]

    business = models.CharField(max_length=2)
    distributor = models.CharField(max_length=3)
    package = models.CharField(max_length=3)
    biz_desc = models.CharField(max_length=200, null=True)
    deleteable = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
