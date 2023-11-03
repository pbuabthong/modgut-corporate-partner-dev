from django.urls import path
from webhook.views import *

urlpatterns = [
    path('webhook_callback', WebhookView.as_view(), name='webhook'),
]
