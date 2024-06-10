from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from account.utils import generate_token


def generate_url_consent_slug(user, contact, consent_type, staff_id, ws_token, hn, is_active, is_permitted, is_parent_permitted):
    encrypted_user_id = str(urlsafe_base64_encode(force_bytes(user.pk)))
    encrypted_parent_id = str(urlsafe_base64_encode(force_bytes("None" if user.parent is None else user.parent.id)))
    encrypted_token = str(generate_token.make_token(user))
    encrypted_contact = str(urlsafe_base64_encode(force_bytes(contact)))
    encrypted_consent_type = str(urlsafe_base64_encode(force_bytes(consent_type)))
    encrypted_staff_id = str(urlsafe_base64_encode(force_bytes(staff_id)))
    encrypted_ws_token = str(urlsafe_base64_encode(force_bytes(ws_token)))
    encrypted_hn = str(urlsafe_base64_encode(force_bytes(hn)))
    encrypted_is_active = str(urlsafe_base64_encode(force_bytes(is_active)))
    encrypted_is_permitted = str(urlsafe_base64_encode(force_bytes(is_permitted)))
    encrypted_is_parent_permitted = str(urlsafe_base64_encode(force_bytes(is_parent_permitted)))
    return f'{encrypted_user_id}/{encrypted_parent_id}/{encrypted_token}/{encrypted_contact}/{encrypted_consent_type}/{encrypted_staff_id}/{encrypted_ws_token}/{encrypted_hn}/{encrypted_is_active}/{encrypted_is_permitted}/{encrypted_is_parent_permitted}'
