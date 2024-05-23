from django.urls import path

from account.views import AccountInfo, CurrentAccountInfo, StaffList, StaffRole, StaffDisplayRole, StaffMaximumAccount, StaffRoleID

urlpatterns = [
    path('info', AccountInfo.as_view()),
    path('info/current', CurrentAccountInfo.as_view()),
    path('list', StaffList.as_view()),
    path('role', StaffRole.as_view()),
    path('role/ids', StaffRoleID.as_view()),
    path('role/display', StaffDisplayRole.as_view()),
    path('max', StaffMaximumAccount.as_view())
]