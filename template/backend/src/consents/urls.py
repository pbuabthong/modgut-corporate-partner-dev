from django.urls import path

from consents.views import ConsentRequest, ConsentResponse

urlpatterns = [
    path('request', ConsentRequest.as_view()),
    path('response', ConsentResponse.as_view()),
]
