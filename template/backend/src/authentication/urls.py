from django.urls import path

from authentication.views import get_token_by_uid

urlpatterns = [
    path('token', get_token_by_uid),
]
