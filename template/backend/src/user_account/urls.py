from django.urls import path

from user_account.views import *

urlpatterns = [
    path('list', UserList.as_view()),
    path('existing', ExistingUser.as_view()),
    path('info', User.as_view()),
    path('check_hn_id', CheckHNAndID.as_view()),
]
