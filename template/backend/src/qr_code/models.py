from django.db import models

MINOR_PACKAGES = ['P4', 'P5']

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

class qr_table(models.Model):
    hash_code = models.CharField(max_length=19, null=True)
    status = models.CharField(max_length=3, choices=STATUS_LIST, null=True, default='NEW')
    test_package = models.CharField(max_length=3,  choices=PACKAGE_CHOICES,  null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
