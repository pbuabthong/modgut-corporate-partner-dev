from django.urls import path, re_path

from customer.views import *

urlpatterns = [
    path('is-permitted', ActivePermission.as_view()),
    path('permission', PermissionRequest.as_view()),
    path('check-hn', CheckHN.as_view()),
    path('info', CustomerBasicInfo.as_view())
]