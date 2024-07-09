from account.models import user_display_role
from authentication.utils import check_active_user
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import Permission
from rest_framework.views import PermissionDenied


def permission_required(req_perm):

    def check_perms(user):
        system_roles = user_display_role.objects.filter(user=user).values_list('display_role__role', flat=True)
        role_perms = list(Permission.objects.filter(group__in=system_roles).values_list('codename', flat=True))
        # Check if the user is active
        if not check_active_user(user):
            raise PermissionDenied
        # Check if the user has the permission (even anon users)
        if req_perm in role_perms:
            return True
        # In case the 403 handler should be called raise the exception
        raise PermissionDenied
    
    return user_passes_test(check_perms)
