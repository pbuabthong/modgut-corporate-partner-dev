from django.urls import path
from dashboard.views import Overview, KitTimeSeries

urlpatterns = [
    path("", Overview.as_view()),
    path("time-series/kits", KitTimeSeries.as_view()),
]
