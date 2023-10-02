from django.urls import path
from dashboard.views import *

urlpatterns = [
    path("", Dashboard_data.as_view()),
]
