from customer.models import register_with_partner
from datetime import datetime


def update_unregistered_to_active(
    partner_obj, staff_obj, customer_obj, permission_method, permission_destination
):
    customer_register_with_partner = register_with_partner.objects.get(
        customer_id=customer_obj.id, partner=partner_obj
    )
    customer_register_with_partner.customer_id = customer_obj.id
    customer_register_with_partner.partner = partner_obj
    customer_register_with_partner.permission_method = permission_method
    customer_register_with_partner.permission_destination = permission_destination
    customer_register_with_partner.permission_requester = staff_obj
    customer_register_with_partner.permission_date = datetime.now()
    customer_register_with_partner.clientship_status = "active"
    customer_register_with_partner.save()
