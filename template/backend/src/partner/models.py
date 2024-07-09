from django.db import models


# Create your models here.
class partner(models.Model):

    TYPE_OF_PARTNERS = [
        ("Group of Hospitals", "Group of Hospitals"),
        ("Group of Wellness Centers", "Group of Wellness Centers"),
        ("Group of Small Partners", "Group of Small Partners"),
        ("Single Hospital", "Single Hospital"),
        ("Single Wellness Center", "Single Wellness Center"),
        ("Single Clinic", "Single Clinic"),
        ("Single Laboratory", "Single Laboratory"),
    ]

    LANGUAGE = [
        ("thai", "Thai"),
        ("english", "English"),
    ]

    HIERARCHY = [
        ("main_partner", "Main Partner"),
        ("affiliate", "Affiliate"),
    ]

    STATUS_OF_PARTNERS = [
        # Activating
        ("pending_to_active", "Pending to Active"),
        ("vm_created", "VM Created"),
        ("disk_backed_up", "Disk Backed Up"),
        ("dns_created", "DNS Created"),
        ("active", "Active"),
        # Deactivating
        ("pending_to_inactive", "Pending to Inactive"),
        ("inactive", "Inactive"),
    ]

    name_en = models.CharField(max_length=256, unique=True)
    name_th = models.CharField(max_length=256, unique=True)
    logo_image = models.CharField(max_length=64, null=True)
    type = models.CharField(max_length=30, choices=TYPE_OF_PARTNERS)
    location = models.TextField(null=True)
    primary_email = models.EmailField(null=True)
    inter_call_code = models.CharField(max_length=30, null=True)
    primary_mobile = models.CharField(max_length=20, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Config
    domain_slug = models.CharField(max_length=64)
    theme_config_key = models.IntegerField()
    max_super_admin = models.IntegerField(default=1)
    max_admin = models.IntegerField(default=3)

    A1_1_is_order_noti_from_modgut_to_partner_customer_allowed = models.BooleanField(
        default=False
    )
    A1_1_1_day2delay_send_report = models.IntegerField(null=True)

    A1_2_is_market_noti_from_modgut_to_partner_customer_allowed = models.BooleanField(
        default=False
    )

    B1_email_notification_language = models.CharField(
        max_length=30, choices=LANGUAGE, default="thai"
    )
    B2_noti_recipient_org = models.CharField(
        max_length=30, choices=HIERARCHY, default="main_partner"
    )
    B2_1_noti_from_modgut_to_partner_email = models.CharField(max_length=256, null=True)
    B2_2_noti_from_modgut_to_partner_doctor = models.BooleanField(default=False)
    B3_noti_from_partner_to_affiliate_email = models.CharField(
        max_length=256, null=True
    )
    B4_1_noti_from_affiliate_to_partner_required = models.BooleanField(default=False)
    B4_2_noti_from_affiliate_to_partner_email = models.CharField(
        max_length=256, null=True
    )
    C1_is_lifestyle_questionnaire_required = models.BooleanField(default=False)
    C1_1_is_lifestyle_questionnaire_mandatory = models.BooleanField(
        default=False, null=True
    )

    accepted_test_kits = models.JSONField(null=True)
    status = models.CharField(
        max_length=30, choices=STATUS_OF_PARTNERS, default="active"
    )
    vm_name = models.CharField(max_length=64, null=True)

    # bitbucket
    app_ver = models.CharField(max_length=10, null=True)
    int_ip = models.CharField(max_length=16, null=True)
    ext_ip = models.CharField(max_length=16, null=True)
    bb_knownhost_uuid = models.CharField(max_length=64, null=True)

    # Actor with action
    created_by = models.IntegerField(null=True)
    updated_by = models.IntegerField(null=True)
    activated_at = models.DateTimeField(null=True)
    activated_by = models.IntegerField(null=True)
    deactivated_at = models.DateTimeField(null=True)
    deactivated_by = models.IntegerField(null=True)
    version_updated_at = models.DateTimeField(null=True)

class partner_template(models.Model):
    app_ver = models.CharField(max_length=10)
    gcp_instance_template_name = models.CharField(max_length=256)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)