from typing import List, Dict
from affiliate.models import affiliate, affiliate_customer
from user_account.models import customer
from partner.models import partner
from customer.models import register_with_partner
from consents.models import consent


def group_by_partner_id(data: List[Dict]) -> List[Dict]:
    result = []
    partner_map = {}

    # Iterate through the data
    for obj in data:
        partner_id = obj["partner_id"]
        affiliate_id = obj["id"]

        # If the partner_id doesn't exist in the dictionary, create a new entry
        if partner_id not in partner_map:
            partner_map[partner_id] = []

        # Add the affiliate_id to the existing list for the partner_id
        partner_map[partner_id].append(affiliate_id)

    # Convert the dictionary to the desired list of dictionaries
    for partner_id, affiliate_ids in partner_map.items():
        result.append({"partner_id": partner_id, "affiliate_ids": affiliate_ids})

    return result


def check_is_partner_customer(customer_id, request_partner):
    if customer_id:
        partner_customer_objs = affiliate_customer.objects.filter(
            customer_id=customer_id, affiliate__partner=request_partner
        )
        return len(partner_customer_objs) > 0
    return False


def check_is_affiliate_customer(customer_id, request_affiliate):
    if customer_id:
        affiliate_customer_objs = affiliate_customer.objects.filter(
            customer_id=customer_id, affiliate=request_affiliate
        )
        return len(affiliate_customer_objs) > 0
    return False


def check_customer_permitted(customer_id, requester_partner_id):
    # new customer, no need to give permission
    if not customer_id:
        return True

    # Get the list of affiliate IDs for the given customer
    customer_affiliate_ids = (
        affiliate_customer.objects.filter(customer_id=customer_id)
        .order_by("created_at")
        .values_list("affiliate_id", flat=True)
    )

    # Get the affiliate objects for the customer's affiliates
    customer_affiliates = affiliate.objects.filter(id__in=customer_affiliate_ids)
    customer_registered_partners = group_by_partner_id(
        list(customer_affiliates.values())
    )

    if customer_registered_partners:
        is_requester_registered = any(
            partner["partner_id"] == requester_partner_id
            for partner in customer_registered_partners
        )

        if not is_requester_registered:
            partner_obj = partner.objects.get(id=requester_partner_id)
            customer_registration_exists = register_with_partner.objects.filter(
                customer_id=customer_id, partner=partner_obj
            ).exists()
        else:
            customer_registration_exists = True
    return customer_registration_exists


def check_customer_consent(customer_id):
    # Check if there are active consents
    is_active = consent.objects.filter(user_id=customer_id, status="active").exists()
    return is_active
