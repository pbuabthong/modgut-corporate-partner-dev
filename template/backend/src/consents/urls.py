from django.urls import path

from consents.views import response_to_consent

urlpatterns = [
    path('response', response_to_consent),
]
