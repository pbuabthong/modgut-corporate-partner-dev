from django.urls import path
from tiny_url.views import Redirect

urlpatterns = [
    path('<str:key>/', Redirect.as_view()),
]