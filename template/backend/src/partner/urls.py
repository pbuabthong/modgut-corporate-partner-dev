from django.urls import path

from partner.views import Partner

urlpatterns = [
    path('name', Partner.as_view()),
]