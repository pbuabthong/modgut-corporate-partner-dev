from django.urls import path, re_path

from pdf_viewer.views import get_report, ReportResponse

urlpatterns = [
    path("response", ReportResponse.as_view()),
    re_path(
        r"^files/(?P<report_hash>\w+)/(?P<report_partner_path>\w+)/(?P<report_name>\w+\/[\w-]+\/report\/[\w-]+\.pdf)$",
        get_report,
        name="get_report",
    ),
]
