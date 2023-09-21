from django.db import models
from django.contrib.auth.models import Permission
# Create your models here.
class CustomPermission(Permission):

    class Meta:
        proxy = True
        default_permissions = ()
        # TODO: update permissions to more formal
        permissions = (
            ("super_super_admin_perm", "Can do everything with super super admin permissions"),
            ("super_admin_perm", "Can do everything with super admin permissions"),
            ("admin_perm", "Can do everything with admin permissions"),
            ("doctor_perm", "Can do everything with doctor permissions"),
            ("nurse_perm", "Can do everything with nurse permissions"),
        )