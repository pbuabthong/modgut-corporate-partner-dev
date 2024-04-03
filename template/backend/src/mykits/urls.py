from django.urls import path

from mykits.views import (
    KitPackage,
    KitRegistration,
    RegisteredKit,
    RegisteredKitList,
    KitInfo,
)

urlpatterns = [
    path("package", KitPackage.as_view()),
    path("register", KitRegistration.as_view()),
    path("registered", RegisteredKit.as_view()),
    path("registered/list", RegisteredKitList.as_view()),
    path("info", KitInfo.as_view()),
]
