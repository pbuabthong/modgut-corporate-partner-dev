from affiliate.models import affiliate_customer
from customer.models import register_with_partner
from consents.models import consent


def check_is_affiliate_customer(customer_id, request_affiliate):
    """
    Check if the customer is an affiliate customer
    If the customer is not a partner customer, then the customer is not an affiliate customer
    """
    is_partner_customer = check_customer_clientship_status(
        customer_id, request_affiliate.partner
    )
    if customer_id and is_partner_customer:
        affiliate_customer_objs = affiliate_customer.objects.filter(
            customer_id=customer_id, affiliate=request_affiliate
        ).exclude(
            hn="" # Exclude the affiliate customer with HN = "" (Case of parent customer)
        )
        return len(affiliate_customer_objs) > 0
    return False


def check_customer_clientship_status(customer_id, request_partner):
    """
    Check if the customer is a partner customer
    """
    customer_register_with_partner = register_with_partner.objects.filter(
        customer_id=customer_id, partner=request_partner, clientship_status="active"
    ).exists()
    return customer_register_with_partner


def check_customer_consent(customer_id):
    # Check if there are active consents
    is_active = consent.objects.filter(user_id=customer_id, status="active").exists()
    return is_active
