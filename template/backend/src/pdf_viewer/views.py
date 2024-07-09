from django.conf import settings
from django.http import Http404, JsonResponse
from django.http.response import FileResponse, HttpResponse
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model

from rest_framework.views import APIView
from rest_framework import status

from pdf_viewer.models import pdf_report
from mykits.models import lab_test
from test_order.models import test_order
from user_account.models import customer
from partner.models import partner
from affiliate.models import affiliate, affiliate_customer

from app_utils.error import CustomErrorAsDict, get_custom_error_dict
from app_utils.send_email_partner import send_email_corp
from mykits.utils import PARTNER_REPORT_READY_STATUSES

from datetime import datetime

import os, logging

logging = logging.getLogger(__name__)

User = get_user_model()

PROJECT_DIR = settings.BASE_DIR
LIST_PROTECTED_PDF_PWD = settings.LIST_PROTECTED_PDF_PWD


class ReportResponse(APIView):

    def get(self, request):
        try:
            # Get parameters from url
            test_kit_code = request.query_params.get("test_kit_code", None)
            lab_test_obj = lab_test.objects.filter(hash_code=test_kit_code).first()
            pdf_report_obj = pdf_report.objects.filter(lab_test=lab_test_obj.id).first()

            # Check if the user is not belong to admin unit,
            # the partner_report_status should be 'Partner Approved Report' before showing the report
            if (
                not request.user.belong_admin_unit
                and lab_test_obj.partner_report_status != "Partner Approved Report"
            ):
                raise CustomErrorAsDict(
                    {
                        "error": "Test report is not ready to be shown",
                        "error_i18n": "testReportNotReady",
                    }
                )

            # Return the file path of the report
            return JsonResponse(
                {
                    "file_path": os.path.join(
                        pdf_report_obj.hash_path_on_partner, pdf_report_obj.real_path_on_partner
                    )
                },
                safe=False,
            )

        except CustomErrorAsDict as e:
            logging.error(f"Error occurred while getting report: {str(e)}")
            return JsonResponse(
                get_custom_error_dict(e),
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:
            logging.error(f"Error occurred while decrypting report data: {error}")
            return JsonResponse(
                {
                    "error": "Internal server error.",
                    "error_i18n": "error500",
                    "info": str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request):
        """
        Send test report to doctor (Update status in D3:lab_test to 'Partner Approved Report')
        @params hash_code   REQUIRED    Hash code of the test kit
        """
        hash_code = request.data.get("hash_code", None)

        try:
            # Get test kit information
            lab_test_obj = get_object_or_404(lab_test, hash_code=hash_code)

            # [VALIDATION] Check if the user is belong to admin unit
            if not request.user.belong_admin_unit:
                raise CustomErrorAsDict(
                    {
                        "error": "You are not allowed to forward test report",
                        "error_i18n": "notAllowedToForwardTestReport",
                    }
                )

            # [VALIDATION] Check if the test report is already sent
            if lab_test_obj.partner_report_status == "Partner Approved Report":
                raise CustomErrorAsDict(
                    {
                        "error": "Test report is already sent to doctor",
                        "error_i18n": "testReportAlreadySent",
                    }
                )

            # [VALIDATION] Check if the test report is not ready to be sent
            if lab_test_obj.partner_report_status not in PARTNER_REPORT_READY_STATUSES:
                raise CustomErrorAsDict(
                    {
                        "error": "Test report is not ready to be sent",
                        "error_i18n": "testReportNotReady",
                    }
                )

            # Update status in lab_test
            lab_test_obj.partner_report_status = "Partner Approved Report"

            # Update the time of sending report to partner's doctor
            test_order_obj = test_order.objects.filter(lab_test_id=lab_test_obj.id).first()
            test_order_obj.show_report2partner_doctor_date = datetime.now()

            # Save the changes
            lab_test_obj.save()
            test_order_obj.save()

            logging.info(
                f"user({request.user}) was sending test report to doctor for test kit (hash_code: {hash_code})."
            )

            # send notification email to Affiliate doctor (G5-1)
            if not settings.BYPASS_EXTERNAL_SERVICE:

                # validate the tube's doctor is exist
                if lab_test_obj.doctor_partner_id:
                    partner_obj         = partner.objects.get(id=lab_test_obj.partner_id)
                    doctor_partner_obj  = User.objects.get(id=lab_test_obj.doctor_partner_id)
                    recipient = dict(id=doctor_partner_obj.id, partner=partner_obj.id, email=doctor_partner_obj.email)

                    send_email_corp(
                        mail_template_no        = 'G5-1',
                        recipient_email_list    = [recipient],
                        pref_lang               = partner_obj.B1_email_notification_language,
                        affiliate_customer_hn   = affiliate_customer.objects.get(customer_id=lab_test_obj.custom_user.user_id_id).hn,
                        sender_id               = request.user.id,
                        partner_name            = partner_obj.name_en if partner_obj.B1_email_notification_language == "english" else partner_obj.name_th,
                        test_order_id           = test_order_obj.order_id,
                        test_order_recived_date = test_order_obj.received_date.strftime("%d/%m/%Y"),
                        test_order_recived_time = test_order_obj.received_date.strftime("%X"),
                        test_order_report_date  = test_order_obj.gen_report_date.strftime("%d/%m/%Y"),
                        test_order_cs_approve_date = test_order_obj.cs_approve_date.strftime("%d/%m/%Y") if test_order_obj.cs_approve_date else test_order_obj.updated_at.strftime("%d/%m/%Y"),
                        lab_test_kit_code       = lab_test_obj.hash_code,
                        affiliate_name          = affiliate.objects.get(id=lab_test_obj.affiliate_id).name_en if partner_obj.B1_email_notification_language == "english" else affiliate.objects.get(id=lab_test_obj.affiliate_id).name_th,
                        lab_test_number         = lab_test_obj.lab_number,
                        customer_title          = lab_test_obj.title,
                        customer_first_name     = lab_test_obj.first_name,
                        customer_middle_name    = lab_test_obj.middle_name,
                        customer_last_name      = lab_test_obj.last_name,
                        partner_domain_slug     = partner_obj.domain_slug
                    )
                
                else:
                    logging.info(f"Message G5-1 doesn't send test report to doctor, because tube's doctor doesn't exist.")

            return JsonResponse({"message": "OK"})

        except Http404:
            logging.error(f"Invalid hash code: {hash_code}")
            return JsonResponse(
                {"error": "Invalid hash code", "error_i18n": "invalidHashCode"},
                status=status.HTTP_404_NOT_FOUND,
            )

        except CustomErrorAsDict as e:
            logging.error(f"Error occured while forwarding test report: {str(e)}")
            return JsonResponse(
                {"error": e.error, "error_i18n": e.error_i18n},
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            logging.error(f"Error occured while sending test report: {str(e)}")
            return JsonResponse(
                {
                    "error": "Error occured while forwarding test report",
                    "error_i18n": "forwardTestReport",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


def get_report(request, report_hash, report_name):
    if request.method == "GET":
        pdf_obj = get_object_or_404(
            pdf_report, hash_path_on_partner=report_hash, real_path_on_partner=report_name
        )
        pdf_path = pdf_obj.real_path_on_partner

        if settings.DEBUG:
            # Serve file directly
            f = open(
                os.path.join(settings.BASE_DIR, "protected/", pdf_path), "rb"
            )
            return FileResponse(f)

        # Tell NGINX to serve file
        response = HttpResponse()
        response["X-Accel-Redirect"] = "/protected/" + pdf_path
        response["Content-Type"] = "application/pdf"
        return response
