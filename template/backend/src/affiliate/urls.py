from django.urls import path

from affiliate.views import AffiliateList, Affiliate

urlpatterns = [
    path('affiliate_list', AffiliateList.as_view()),
    path('info', Affiliate.as_view()),
]