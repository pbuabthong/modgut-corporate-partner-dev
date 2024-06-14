from typing import List, Dict
from affiliate.models import affiliate, affiliate_customer
from user_account.models import customer
from partner.models import partner
from customer.models import register_with_partner
from consents.models import consent


def check_is_affiliate_customer(customer_id, request_affiliate, request_partner):
    if customer_id:
        affiliate_customer_objs = affiliate_customer.objects.filter(
            customer_id=customer_id, affiliate=request_affiliate
        )
        return len(affiliate_customer_objs) > 0
    return False


def check_customer_clientship_status(customer_id, request_partner):
    customer_register_with_partner = register_with_partner.objects.filter(
        customer_id=customer_id, partner=request_partner, clientship_status="active"
    ).exists()
    return customer_register_with_partner


def check_customer_consent(customer_id):
    # Check if there are active consents
    is_active = consent.objects.filter(user_id=customer_id, status="active").exists()
    return is_active