from django.urls import path

from mykits.views import KitPackage, KitRegistration

urlpatterns = [
    path('package', KitPackage.as_view()),
    path('register', KitRegistration.as_view())
]