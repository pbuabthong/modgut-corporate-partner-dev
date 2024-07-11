"""
URL configuration for corp_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include

import notifications.urls

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("authentication.urls")),
    path("api/consent/", include("consents.urls")),
    path("api/report/", include("pdf_viewer.urls")),
    path("api/customer_account/", include("user_account.urls")),
    path("api/staff_account/", include("account.urls")),
    path("api/affiliate/", include("affiliate.urls")),
    path("api/partner/", include("partner.urls")),
    path("api/kit/", include("mykits.urls")),
    path("api/dashboard/", include("dashboard.urls")),
    path("api/questionnaire/", include("questionnaire.urls")),
    path("api/tiny_url", include("tiny_url.urls")),
    path("api/notifications/", include(notifications.urls)),
    path("api/partner-customer/", include("customer.urls")),
    path("api/app-version/", include("app_version.urls")),
]
