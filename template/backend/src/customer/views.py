from django.utils.decorators import method_decorator
from authentication.decorators import permission_required

from rest_framework import status
from rest_framework.views import APIView
from django.http import JsonResponse
from datetime import datetime
import logging

from django.conf import settings
from customer.utils import group_by_partner_id
from customer.models import register_with_partner
from partner.models import partner
from account.models import User
from user_account.models import customer
from consents.models import consent
from affiliate.models import affiliate, affiliate_customer

logging = logging.getLogger(__name__)


class ActivePermission(APIView):
    def get(self, request):
        try:
            customer_id = request.GET.get("customer_id")
            customer_obj = customer.objects.get(pk=customer_id)
            is_minor_customer = customer_obj.parent

            partner_customer_objs = affiliate_customer.objects.filter(
                customer_id=customer_id, affiliate__partner=request.user.partner
            )
            affiliate_customer_objs = affiliate_customer.objects.filter(
                customer_id=customer_id, affiliate=request.user.affiliate
            )

            # Get the list of affiliate IDs for the given customer
            customer_affiliate_ids = (
                affiliate_customer.objects.filter(customer_id=customer_id)
                .order_by("created_at")
                .values_list("affiliate_id", flat=True)
            )

            # Get the affiliate objects for the customer's affiliates
            customer_affiliates = affiliate.objects.filter(
                id__in=customer_affiliate_ids
            )
            customer_registered_partners = group_by_partner_id(
                list(customer_affiliates.values())
            )

            # Check if there are active consents
            is_active = consent.objects.filter(
                user_id=customer_id, status="active"
            ).exists()

            requester_partner_id = request.user.partner.id
            parent_registration_exists = None

            if customer_registered_partners:
                is_requester_registered = any(
                    partner["partner_id"] == requester_partner_id
                    for partner in customer_registered_partners
                )

                if not is_requester_registered:
                    partner_obj = partner.objects.get(id=requester_partner_id)
                    customer_registration_exists = register_with_partner.objects.filter(
                        user=customer_id, partner=partner_obj
                    ).exists()
                else:
                    customer_registration_exists = True

            if is_minor_customer:
                parent_id = customer_obj.parent.id

                parent_affiliate_ids = (
                    affiliate_customer.objects.filter(customer_id=parent_id)
                    .order_by("created_at")
                    .values_list("affiliate_id", flat=True)
                )

                parent_affiliates = affiliate.objects.filter(
                    id__in=parent_affiliate_ids
                )
                parent_registered_partners = group_by_partner_id(
                    list(parent_affiliates.values())
                )

                if parent_registered_partners:
                    is_requester_registered = any(
                        partner["partner_id"] == requester_partner_id
                        for partner in parent_registered_partners
                    )
                    if not is_requester_registered:
                        parent_registration_exists = (
                            register_with_partner.objects.filter(
                                user=parent_id, partner=partner_obj
                            ).exists()
                        )
                    else:
                        parent_registration_exists = True

            if is_minor_customer:
                return JsonResponse(
                    {
                        "is_partner_customer": len(partner_customer_objs) > 0,
                        "is_affiliate_customer": len(affiliate_customer_objs) > 0,
                        "is_active": is_active,
                        "is_permitted": customer_registration_exists,
                        "is_parent_permitted": parent_registration_exists,
                    }
                )
            return JsonResponse(
                {
                    "is_partner_customer": len(partner_customer_objs) > 0,
                    "is_affiliate_customer": len(affiliate_customer_objs) > 0,
                    "is_active": is_active,
                    "is_permitted": customer_registration_exists,
                }
            )

        except Exception as e:
            logging.error(
                "Error while checking Customer's Permitted and Consent."
            )
            return JsonResponse(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class PermissionRequest(APIView):
    @method_decorator(permission_required("create_customer"))
    def post(self, request):
        try:
            hn = request.data.get("hn")
            if not hn:
                return JsonResponse(
                    {
                        "error": "HN is required",
                        "error_i18n": "hnIsRequired",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            customer_id = request.data.get("customer_id")
            parent_id = request.data.get("parent_id", None)
            permission_method = request.data.get("permission_method")
            permission_destination = request.data.get("permission_destination")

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

            # Get partner object
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)

            # Get staff object
            staff_obj = User.objects.get(
                id=request.user.id, partner=settings.PARTNER_ID
            )

            try:
                affiliate_customer_obj = affiliate_customer()
                affiliate_customer_obj.hn = hn
                affiliate_customer_obj.customer_id = customer_id
                affiliate_customer_obj.affiliate = request.user.affiliate
                affiliate_customer_obj.save()
                customer_register_with_partner = register_with_partner()
                customer_register_with_partner.user = customer_id
                customer_register_with_partner.partner = partner_obj
                customer_register_with_partner.permission_method = permission_method
                customer_register_with_partner.permission_destination = (
                    permission_destination
                )
                customer_register_with_partner.permission_requester = staff_obj
                customer_register_with_partner.permission_date = datetime.now()
                customer_register_with_partner.save()

                if parent_id:
                    affiliate_parent_obj = affiliate_customer()
                    affiliate_parent_obj.customer_id = customer_id
                    affiliate_parent_obj.affiliate = request.user.affiliate
                    affiliate_parent_obj.save()
                    parent_register_with_partner = register_with_partner()
                    parent_register_with_partner.user = customer_id
                    parent_register_with_partner.partner = partner_obj
                    parent_register_with_partner.permission_method = permission_method
                    parent_register_with_partner.permission_destination = (
                        permission_destination
                    )
                    parent_register_with_partner.permission_requester = staff_obj
                    parent_register_with_partner.permission_date = datetime.now()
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
            logging.error(
                "Error while Request Permission."
            )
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
