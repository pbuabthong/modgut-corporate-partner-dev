from django.urls import path

from app_version.views import (
    AppVersion,
)

urlpatterns = [
    path("current", AppVersion.as_view()),
]
