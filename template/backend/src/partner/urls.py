from django.urls import path

from partner.views import PartnerInfo, WebConfig

urlpatterns = [
    path('info', PartnerInfo.as_view()),
    path('config', WebConfig.as_view())
]