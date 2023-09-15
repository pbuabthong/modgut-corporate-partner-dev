from django.urls import path

from consents.views import send_consent_request, response_to_consent

urlpatterns = [
    path('request', send_consent_request),
    path('response', response_to_consent),
]
