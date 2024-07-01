from django.urls import path, re_path

from consents.views import (
    ConsentRequest,
    ConsentResponse,
    Consent,
    get_report_consent,
    get_report_reg_partner,
    ConsentInfo,
    ActiveConsent,
    ConsentWithdraw,
)

urlpatterns = [
    path("request", ConsentRequest.as_view()),
    path("response", ConsentResponse.as_view()),
    path("consent", Consent.as_view()),
    path("is_active", ActiveConsent.as_view()),
    path("info", ConsentInfo.as_view()),
    path("withdraw", ConsentWithdraw.as_view()),
    re_path(
        r"^files/(?P<report_hash>\w+)/(?P<report_name>\w+\/consent\/\w+\.pdf)$",
        get_report_consent,
        name="get_report_consent",
    ),
    re_path(
        r"^files/(?P<report_hash>\w+)/(?P<report_name>\w+\/reg_partner\/\w+\.pdf)$",
        get_report_reg_partner,
        name="get_report_reg_partner",
    ),
]
