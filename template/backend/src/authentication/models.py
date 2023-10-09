from django.db import models
from django.contrib.auth.models import Permission
# Create your models here.
class CustomPermission(Permission):

    class Meta:
        proxy = True
        default_permissions = ()
        # TODO: update permissions to more formal
        permissions = (
            ("view_staff_account", "View staff account (Super Admin, Site Admin (only in their own affiliate))"),
            ("create_staff_account", "Create staff account (Super Admin, Site Admin (only in their own affiliate))"),
            ("edit_staff_account", "Edit staff account (Super Admin, Site Admin (only in their own affiliate))"),
        )