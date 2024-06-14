from django.utils.decorators import method_decorator
from authentication.decorators import permission_required
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.views import APIView
from django.http import JsonResponse
from datetime import datetime
import logging

from django.conf import settings
from customer.utils import (
    check_is_affiliate_customer,
    check_customer_clientship_status,
    check_customer_consent,
)
from user_account.utils import check_unique_identification_card_number
from customer.models import register_with_partner
from partner.models import partner
from account.models import User
from user_account.models import customer
from user_profile.models import custom_user
from consents.models import consent
from affiliate.models import affiliate, affiliate_customer

from user_profile.serializers import BasicInfoSerializer

logging = logging.getLogger(__name__)


class ActivePermission(APIView):
    def get(self, request):
        try:
            customer_id = request.GET.get("customer_id", None)

            # for new minor customer
            parent_id = request.GET.get("parent_id", None)
            is_minor_customer = request.GET.get("is_minor_customer", False)

            if not customer_id:
                if not parent_id or not is_minor_customer:
                    return JsonResponse(
                        {
                            "error": "parent_id and is_minor_customer is require when customer_id is NoneType"
                        }
                    )

            # for existing adult/minor customer
            if customer_id:
                customer_obj = customer.objects.get(pk=customer_id)
                is_minor_customer = customer_obj.parent is not None

            # get parent permitted for minor customer
            if is_minor_customer:
                if not customer_id and parent_id:
                    parent_is_partner_customer = check_customer_clientship_status(
                        parent_id, request.user.partner
                    )
                    parent_is_affiliate_customer = check_is_affiliate_customer(
                        parent_id, request.user.affiliate, request.user.partner
                    )
                elif customer_id:
                    parent_is_partner_customer = check_customer_clientship_status(
                        customer_obj.parent.id, request.user.partner
                    )
                    parent_is_affiliate_customer = check_is_affiliate_customer(
                        customer_obj.parent.id,
                        request.user.affiliate,
                        request.user.partner,
                    )

            customer_is_partner_customer = check_customer_clientship_status(
                customer_id, request.user.partner
            )
            customer_is_affiliate_customer = check_is_affiliate_customer(
                customer_id, request.user.affiliate, request.user.partner
            )
            is_active = check_customer_consent(customer_id)

            if is_minor_customer:
                return JsonResponse(
                    {
                        "is_active": is_active,
                        "is_partner_customer": customer_is_partner_customer,
                        "is_affiliate_customer": customer_is_affiliate_customer,
                        "parent_is_partner_customer": parent_is_partner_customer,
                        "parent_is_affiliate_customer": parent_is_affiliate_customer,
                    }
                )
            return JsonResponse(
                {
                    "is_active": is_active,
                    "is_partner_customer": customer_is_partner_customer,
                    "is_affiliate_customer": customer_is_affiliate_customer,
                }
            )

        except Exception as e:
            logging.error("Error while checking Customer's Permitted and Consent.")
            return JsonResponse(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class PermissionRequest(APIView):
    @method_decorator(permission_required("create_customer"))
    def post(self, request):
        try:
            # hn = request.data.get("hn")
            # if not hn:
            #     return JsonResponse(
            #         {
            #             "error": "HN is required",
            #             "error_i18n": "hnIsRequired",
            #         },
            #         status=status.HTTP_400_BAD_REQUEST,
            #     )

            customer_id = request.data.get("customer_id")
            parent_id = request.data.get("parent_id", None)
            permission_method = request.data.get("permission_method")
            permission_destination = request.data.get("permission_destination")

            # # Check if the HN is already used
            # is_hn_already_used = affiliate_customer.objects.filter(
            #     hn=hn, affiliate=request.user.affiliate
            # ).exists()

            # if is_hn_already_used:
            #     return JsonResponse(
            #         {
            #             "error": "HN is already used",
            #             "error_i18n": "hnIsAlreadyUsed",
            #         },
            #         status=status.HTTP_400_BAD_REQUEST,
            #     )

            # Get partner object
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)

            # Get staff object
            staff_obj = User.objects.get(
                id=request.user.id, partner=settings.PARTNER_ID
            )

            try:
                customer_register_with_partner = register_with_partner()
                customer_register_with_partner.customer_id = customer_id
                customer_register_with_partner.partner = partner_obj
                customer_register_with_partner.permission_method = permission_method
                customer_register_with_partner.permission_destination = (
                    permission_destination
                )
                customer_register_with_partner.permission_requester = staff_obj
                customer_register_with_partner.permission_date = datetime.now()
                customer_register_with_partner.clientship_status = "active"
                customer_register_with_partner.save()

                if parent_id:
                    parent_register_with_partner = register_with_partner()
                    parent_register_with_partner.customer_id = customer_id
                    parent_register_with_partner.partner = partner_obj
                    parent_register_with_partner.permission_method = permission_method
                    parent_register_with_partner.permission_destination = (
                        permission_destination
                    )
                    parent_register_with_partner.permission_requester = staff_obj
                    parent_register_with_partner.permission_date = datetime.now()
                    parent_register_with_partner.clientship_status = "active"
                    parent_register_with_partner.save()

                return JsonResponse(
                    {
                        "message": "Create consent success",
                        "message_i18n": "success.givenConsent",
                    }
                )

            except Exception as error:
                logging.error(
                    "Can't create affiliate_customer and customer_register_with_partner."
                )
                return JsonResponse(
                    {
                        "error": str(error),
                    },
                )

        except Exception as error:
            logging.error("Error while Request Permission.")
            return JsonResponse(
                {
                    "error": str(error),
                },
            )


class CheckHN(APIView):
    def get(self, request):
        hn = request.query_params.get("hn")

        # Check if the HN is already used
        is_hn_already_used = affiliate_customer.objects.filter(
            hn=hn, affiliate=request.user.affiliate
        ).exists()

        if is_hn_already_used:
            return JsonResponse(
                {
                    "error": "HN is already used",
                    "error_i18n": "hnIsAlreadyUsed",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return JsonResponse(
            {
                "message": "pass",
            },
        )


class CustomerBasicInfo(APIView):
    def get(self, request):
        customer_id = request.query_params.get("customer_id")

        custom_user_obj = get_object_or_404(custom_user, user_id=customer_id)
        serializer = BasicInfoSerializer(
            custom_user_obj,
            context={"customer_id": customer_id, "affiliate": request.user.affiliate},
        )
        return JsonResponse(serializer.data)
