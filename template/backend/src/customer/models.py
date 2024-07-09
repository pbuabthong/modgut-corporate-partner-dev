from django.db import models
from partner.models import partner
from account.models import User

SECRET_KEY = (
    ("1", "This is a Key!!!"),
    ("2", "This is a Key$$$"),
    ("3", "This is a Key???"),
)

# Create your models here.
class register_with_partner(models.Model):
    PERMISSION_METHODS = [
        ('default', 'Partner Default'),
        ('partner_sms', 'Partner SMS'),
        ('partner_email', 'Partner Email'),
        ('partner_paper', 'Partner Paper'),
    ]
    CLIENTSHIP_STATUSES = [
        ('active', 'Active'),
        ('unregistered', 'Unregistered'),
    ]
    customer_id = models.IntegerField() # d3:account_user.id (customer_id)
    partner = models.ForeignKey(partner, on_delete=models.CASCADE)
    clientship_status = models.CharField(max_length=32, choices=CLIENTSHIP_STATUSES, default="active")
    permission_requester = models.ForeignKey(User, on_delete=models.CASCADE)
    
    permission_method = models.CharField(max_length=50, choices=PERMISSION_METHODS, null=True, default="default")
    permission_destination = models.CharField(max_length=100, null=True, default="default")
    permission_date = models.DateField(null=True)

    permission_provider = models.IntegerField(null=True)
    protected_pwd = models.CharField(max_length=1, null=True)
    hash_path = models.CharField(max_length=32, null=True)
    real_path = models.CharField(max_length=100, null=True)
    key = models.CharField(max_length=1, choices=SECRET_KEY, null=True)

    version = models.CharField(max_length=10, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)