from django.urls import path

from partner.views import PartnerInfo, WebConfig, MasterCode

urlpatterns = [
    path('info', PartnerInfo.as_view()),
    path('config', WebConfig.as_view()),
    path('mastercode', MasterCode.as_view())
]