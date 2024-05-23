from django.urls import path, re_path

from customer.views import ActivePermission, PermissionRequest, CheckHN

urlpatterns = [
    path('is_permitted', ActivePermission.as_view()),
    path('permission', PermissionRequest.as_view()),
    path('check_hn', CheckHN.as_view())
]