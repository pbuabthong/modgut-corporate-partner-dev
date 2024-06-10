from django.contrib.auth import get_user_model
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str

from account.utils import generate_token

from user_account.models import customer

import logging

User = get_user_model()

logging = logging.getLogger(__name__)


def decrypt_customer_info(
    request,
    uidb64,
    pidb64,
    token,
    contact,
    consent_type,
    staff_id,
    ws_token,
    hn,
    is_active,
    is_permitted,
    is_parent_permitted,
):
    uid = force_str(urlsafe_base64_decode(uidb64))
    pid = force_str(urlsafe_base64_decode(pidb64))
    contact = force_str(urlsafe_base64_decode(contact))
    consent_type = force_str(urlsafe_base64_decode(consent_type))
    staff_id = force_str(urlsafe_base64_decode(staff_id))
    ws_token = force_str(urlsafe_base64_decode(ws_token))
    hn = force_str(urlsafe_base64_decode(hn))
    is_active = force_str(urlsafe_base64_decode(is_active))
    is_permitted = force_str(urlsafe_base64_decode(is_permitted))
    is_parent_permitted = force_str(urlsafe_base64_decode(is_parent_permitted))

    try:
        customer_obj = customer.objects.get(pk=uid)
    except Exception as e:
        customer_obj = None
        logging.error(f"Customer (id:{uid}) does not exist.")
        raise Exception(str(e))

    try:
        staff_obj = User.objects.get(pk=staff_id)
    except Exception as e:
        staff_obj = None

    if customer_obj and generate_token.check_token(customer_obj, token):
        logging.info(f"Successfully decrypt customer info.")
        return [
            uid,
            pid,
            contact,
            consent_type,
            staff_id,
            ws_token,
            hn,
            is_active,
            is_permitted,
            is_parent_permitted,
        ]
