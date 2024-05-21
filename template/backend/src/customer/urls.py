from django.urls import path, re_path

from customer.views import ActivePermission, PermissionRequest

urlpatterns = [
    path('is_permission', ActivePermission.as_view()),
    path('permission', PermissionRequest.as_view()),
]