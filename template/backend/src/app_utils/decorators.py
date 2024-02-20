from django.conf import settings
from django.http import JsonResponse

from rest_framework.views import PermissionDenied, status

from app_utils.error import CustomErrorAsDict
from account.utils import check_permission

from partner.models import partner
from partner.utils import is_single_partner

from functools import wraps


def enabled_web_config(config):

    def decorator(view_func):
        @wraps(view_func)
        def _wrapper_view(request, *args, **kwargs):
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            if getattr(partner_obj, config):
                return view_func(request, *args, **kwargs)
            try:
                raise CustomErrorAsDict(
                    {
                        "error": f"Web config {config} is not enabled",
                        "error_i18n": f"webConfig.{config}",
                    }
                )
            except CustomErrorAsDict as e:
                return JsonResponse(
                    {"error": e.error, "error_i18n": e.error_i18n},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        return _wrapper_view

    return decorator


def any_permission_required(permissions):
    """
    Custom permission function to check if the user has any of the specified permissions.
    """

    def decorator(view_func):
        @wraps(view_func)
        def _wrapper_view(request, *args, **kwargs):
            has_perm = check_permission(request.user, permissions)
            if has_perm:
                return view_func(request, *args, **kwargs)
            raise PermissionDenied()

        return _wrapper_view

    return decorator


def restrict_partner_type(is_group=False):
    """
    Check if the partner type is allowed to access the view.
    @param is_group: If the view is for a group partner, set this to True.
    """

    def decorator(view_func):
        @wraps(view_func)
        def _wrapper_view(request, *args, **kwargs):
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            # If the partner is a single partner and the view is for a group partner, raise a permission error.
            if is_single_partner(partner_obj.type) and not is_group:
                raise CustomErrorAsDict(
                    {
                        "error": "Your company is not allowed to access this view",
                        "error_i18n": "partnerTypeNotAllowed",
                    }
                )
            return view_func(request, *args, **kwargs)

        return _wrapper_view

    return decorator
