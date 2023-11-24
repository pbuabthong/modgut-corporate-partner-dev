from django.urls import path

from partner.views import PartnerInfo

urlpatterns = [
    path('info', PartnerInfo.as_view()),
]