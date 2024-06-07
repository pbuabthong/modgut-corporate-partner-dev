from django.db import models
from django.contrib.auth.models import Permission


# Create your models here.
class CustomPermission(Permission):

    class Meta:
        proxy = True
        default_permissions = ()
        permissions = (
            # Dashboard
            ("custom_view_dashboard", "View dashboard"),
            # Account (Staff Account)
            ("view_staff_account", "View staff account"),
            ("create_staff_account", "Create staff account"),
            ("edit_staff_account", "Edit staff account"),
            ("view_profile", "View own profile"),
            ("edit_profile", "Edit own profile"),
            # Web Config
            ("view_web_config", "View web configuration"),
            ("edit_web_config", "Edit web configuration"),
            # Display Role
            ("custom_view_display_role", "View display role"),
            ("edit_display_role", "Edit display role"),
            # Test Kit
            ("view_test_kit", "View test kit"),
            ("create_test_kit", "Create test kit"),
            ("forward_test_report", "Forward test report"),
            # Affiliate
            ("custom_view_affiliate", "Custom view affiliate"),
            ("custom_view_assigned_affiliate", "Custom view assigned affiliate"),
            ("create_affiliate", "Create affiliate"),
            ("edit_affiliate", "Edit affiliate"),
            # Customer
            ("custom_view_customer", "View customer"),
            ("create_customer", "Create customer"),
            ("edit_customer", "Edit customer"),
            # TODO: Report
        )
