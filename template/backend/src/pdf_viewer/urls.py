from django.urls import path, re_path

from pdf_viewer.views import get_report, ReportResponse

urlpatterns = [
    path("response", ReportResponse.as_view()),
    re_path(
        r"^files/(?P<report_hash>\w+\/\w+\/\w+)/(?P<report_name>\w+\/[\w-]+\/report\/[\w-]+\.pdf)$",
        get_report,
        name="get_report",
    ),
]
