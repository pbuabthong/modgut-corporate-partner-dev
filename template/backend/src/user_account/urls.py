from django.urls import path

from user_account.views import *

urlpatterns = [
    path('list', UserList.as_view()),
    path('existing', ExistingUser.as_view()),
    path('info', User.as_view()),
    path('basic-info', UserBasicInfo.as_view()),
    path('parent', Parent.as_view())
]
