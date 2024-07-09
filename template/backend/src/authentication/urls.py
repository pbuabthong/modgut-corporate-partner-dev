from django.urls import path

from authentication.views import CSRFToken, LoginWithUsername, Logout, LoginRequestOtp, LoginWithOtp, Password

urlpatterns = [
    path('csrf', CSRFToken.as_view()),
    path('login/request-otp', LoginRequestOtp.as_view()),
    path('login/otp', LoginWithOtp.as_view()),
    path('login/username', LoginWithUsername.as_view()),
    path('logout', Logout.as_view()),
    path('password', Password.as_view()),
]
