from django.http import JsonResponse
from rest_framework import status
from functools import wraps

def permission_required(permission_name):
    def decorator(func):
        @wraps(func)
        def wrapper(self, request, *args, **kwargs):
            if not request.user.has_perm(permission_name):
                return JsonResponse({
                    'error': 'No Permission',
                    'error_i18n': 'error.noPermission'
                }, status=status.HTTP_403_FORBIDDEN)
            return func(self, request, *args, **kwargs)
        return wrapper
    return decorator