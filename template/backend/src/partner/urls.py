from django.urls import path

from partner.views import Partner

urlpatterns = [
    path('partner_name', Partner.as_view()),
]