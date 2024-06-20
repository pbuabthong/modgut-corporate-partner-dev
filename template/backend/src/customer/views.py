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
from customer.models import register_with_partner
from partner.models import partner
from account.models import User
from user_account.models import customer
from user_profile.models import custom_user
from affiliate.models import affiliate_customer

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
                        parent_id, request.user.affiliate
                    )
                elif customer_id:
                    parent_is_partner_customer = check_customer_clientship_status(
                        customer_obj.parent.id, request.user.partner
                    )
                    parent_is_affiliate_customer = check_is_affiliate_customer(
                        customer_obj.parent.id, request.user.affiliate
                    )

            customer_is_partner_customer = check_customer_clientship_status(
                customer_id, request.user.partner
            )
            customer_is_affiliate_customer = check_is_affiliate_customer(
                customer_id, request.user.affiliate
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
