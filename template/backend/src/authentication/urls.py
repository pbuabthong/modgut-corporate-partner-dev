from django.urls import path

from authentication.views import LoginWithUsername, Logout

urlpatterns = [
    path('login/username', LoginWithUsername.as_view()),
    path('logout', Logout.as_view()),
]
