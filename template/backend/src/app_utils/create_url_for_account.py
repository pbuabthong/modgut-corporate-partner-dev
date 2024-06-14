from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from account.utils import generate_token


def generate_url_consent_slug(user, contact, consent_type, staff_id, ws_token, is_minor_customer, is_active, is_partner_customer, parent_is_partner_customer):
    encrypted_user_id = str(urlsafe_base64_encode(force_bytes(user.pk)))
    encrypted_parent_id = str(urlsafe_base64_encode(force_bytes("None" if user.parent is None else user.parent.id)))
    encrypted_token = str(generate_token.make_token(user))
    encrypted_contact = str(urlsafe_base64_encode(force_bytes(contact)))
    encrypted_consent_type = str(urlsafe_base64_encode(force_bytes(consent_type)))
    encrypted_staff_id = str(urlsafe_base64_encode(force_bytes(staff_id)))
    encrypted_ws_token = str(urlsafe_base64_encode(force_bytes(ws_token)))
    encrypted_is_minor_customer = str(urlsafe_base64_encode(force_bytes(is_minor_customer)))
    encrypted_is_active = str(urlsafe_base64_encode(force_bytes(is_active)))
    encrypted_is_partner_customer = str(urlsafe_base64_encode(force_bytes(is_partner_customer)))
    encrypted_parent_is_partner_customer = str(urlsafe_base64_encode(force_bytes(parent_is_partner_customer)))
    return f'{encrypted_user_id}/{encrypted_parent_id}/{encrypted_token}/{encrypted_contact}/{encrypted_consent_type}/{encrypted_staff_id}/{encrypted_ws_token}/{encrypted_is_minor_customer}/{encrypted_is_active}/{encrypted_is_partner_customer}/{encrypted_parent_is_partner_customer}'
