from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from account.utils import generate_token


def generate_url_consent_slug(user, contact, consent_method, staff_id, ws_token):
    encrypted_user_id = str(urlsafe_base64_encode(force_bytes(user.pk)))
    encrypted_token = str(generate_token.make_token(user))
    encrypted_contact = str(urlsafe_base64_encode(force_bytes(contact)))
    encrypted_consent_method = str(urlsafe_base64_encode(force_bytes(consent_method)))
    encrypted_staff_id = str(urlsafe_base64_encode(force_bytes(staff_id)))
    encrypted_ws_token = str(urlsafe_base64_encode(force_bytes(ws_token)))
    return f'{encrypted_user_id}/{encrypted_token}/{encrypted_contact}/{encrypted_consent_method}/{encrypted_staff_id}/{encrypted_ws_token}'
