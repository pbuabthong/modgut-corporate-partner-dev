from django.db import models

# Create your models here.
class partner(models.Model):

    TYPE_OF_PARTNERS = [
        ('Group of Hospitals', 'Group of Hospitals'),
        ('Single Hospital', 'Single Hospital'),
        ('Group of Wellness Centers', 'Group of Wellness Centers'),
        ('Single Wellness Center', 'Single Wellness Center'),
        ('Single Clinic', 'Single Clinic'),
    ]
    
    LANGUAGE = [
        ('thai', 'Thai'),
        ('english', 'English'),
    ]

    name = models.CharField(max_length=256)
    logo_image = models.CharField(max_length=64, null=True)
    type = models.CharField(max_length=30, choices=TYPE_OF_PARTNERS)
    location = models.TextField(null=True)
    primary_email = models.EmailField(null=True)
    inter_call_code = models.CharField(max_length=30, null=True)
    primary_mobile = models.CharField(max_length=15, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Config
    domain_slug = models.CharField(max_length=16)
    theme_config_key = models.IntegerField()
    max_super_admin = models.IntegerField(default=1)
    max_admin = models.IntegerField(default=3)

    allow_direct_contact = models.BooleanField()
    pref_lang = models.CharField(max_length=15, choices=LANGUAGE)
    notify_lang = models.CharField(max_length=15, choices=LANGUAGE)
    is_lifestyle_questionnaire_required = models.BooleanField()
    is_report_send_to_customer = models.BooleanField()
    required_modgut_doctor_approver = models.BooleanField()
    required_head_approver = models.BooleanField()