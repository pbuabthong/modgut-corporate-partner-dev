from django.db import models
from partner.models import partner
from account.models import User

# Create your models here.
class register_with_partner(models.Model):
    PERMISSION_METHODS = [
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
    permission_method = models.CharField(max_length=50, choices=PERMISSION_METHODS)
    permission_destination = models.CharField(max_length=100, null=True)
    permission_requester = models.ForeignKey(User, on_delete=models.CASCADE)
    permission_date = models.DateField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)