from django.urls import path

from user_account.views import *

urlpatterns = [
    path('list', UserList.as_view()),
    path('check', ExistingUser.as_view()),
]
