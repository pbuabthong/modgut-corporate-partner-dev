from django.urls import path

from account.views import AccountInfo, CurrentAccountInfo, StaffList

urlpatterns = [
    path('info', AccountInfo.as_view()),
    path('info/current', CurrentAccountInfo.as_view()),
    path('list', StaffList.as_view()),
]