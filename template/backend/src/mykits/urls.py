from django.urls import path

from mykits.views import KitPackage

urlpatterns = [
    path('package', KitPackage.as_view()),
]