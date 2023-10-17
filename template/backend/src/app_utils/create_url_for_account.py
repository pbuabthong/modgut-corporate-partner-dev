from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from account.utils import generate_token


def generate_url_consent_slug(request, user, contact, consent_type, staff_id):
    return str(urlsafe_base64_encode(force_bytes(user.pk))) + '/' + str(generate_token.make_token(user)) + '/' + str(urlsafe_base64_encode(force_bytes(contact))) + '/' + str(urlsafe_base64_encode(force_bytes(consent_type))) + '/' + str(urlsafe_base64_encode(force_bytes(staff_id)))
