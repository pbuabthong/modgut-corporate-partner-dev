from django.urls import path

from affiliate.views import AffiliateList

urlpatterns = [
    path('affiliate_list', AffiliateList.as_view()),
]