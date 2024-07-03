from django.conf import settings

from customer.models import register_with_partner
from partner.models import partner

from datetime import datetime


def update_unregistered_to_active(
    staff_obj,
    customer_id,
    permission_method,
    permission_destination,
    permission_provider_id,
    key,
    real_path,
    hash_path,
    owner_pwd,
    version,
):
    customer_register_with_partner = register_with_partner.objects.get(
        customer_id=customer_id, partner_id=settings.PARTNER_ID
    )

    partner_obj = partner.objects.get(id=settings.PARTNER_ID)
    customer_register_with_partner.partner = partner_obj

    customer_register_with_partner.permission_method = permission_method
    customer_register_with_partner.permission_destination = permission_destination
    customer_register_with_partner.permission_requester = staff_obj
    customer_register_with_partner.permission_date = datetime.now()
    customer_register_with_partner.clientship_status = "active"
    customer_register_with_partner.permission_provider = permission_provider_id

    customer_register_with_partner.key = key
    customer_register_with_partner.hash_path = hash_path
    customer_register_with_partner.real_path = real_path
    customer_register_with_partner.protected_pwd = owner_pwd

    customer_register_with_partner.version = version

    customer_register_with_partner.save()
