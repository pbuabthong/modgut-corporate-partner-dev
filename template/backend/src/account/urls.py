from django.urls import path

from account.views import AccountInfo, StaffList

urlpatterns = [
    path('info', AccountInfo.as_view()),
    path('staff_list', StaffList.as_view()),
]