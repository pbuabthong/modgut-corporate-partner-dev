from django.urls import path

from mykits.views import KitPackage, KitRegistration, RegisteredKitList

urlpatterns = [
    path('package', KitPackage.as_view()),
    path('register', KitRegistration.as_view()),
    path('registered/list', RegisteredKitList.as_view())
]