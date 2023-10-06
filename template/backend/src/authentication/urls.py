from django.urls import path

from authentication.views import CSRFToken, LoginWithUsername, Logout

urlpatterns = [
    path('csrf', CSRFToken.as_view()),
    path('login/username', LoginWithUsername.as_view()),
    path('logout', Logout.as_view()),
]
