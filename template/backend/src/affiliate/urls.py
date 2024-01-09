from django.urls import path

from affiliate.views import AffiliateList, Affiliate, CurrentAffiliate

urlpatterns = [
    path('list', AffiliateList.as_view()),
    path('info', Affiliate.as_view()),
    path('current', CurrentAffiliate.as_view())
]