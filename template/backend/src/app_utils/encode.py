import siphash
from consents.models import consent
from django.conf import settings


# Siphash to a 16-digit code Ex. "021c574152a66289"
def hash(text, key):
    msg = text
    hash = siphash.SipHash_2_4(bytes(settings.LIST_KEY[key-1], 'utf-8'),bytes(msg, 'utf-8')).hexdigest()
    decoded_hash = hash.decode('utf-8')
    return decoded_hash


def hash_route_to_view_pdf_consent(text):
    try:
        key = 1
        for i in range(1, len(settings.LIST_KEY) + 1):
            if i == 1:
                new_hash = hash(text, i)
                key = i
            elif len(consent.objects.using('db_3').filter(hash_path = new_hash, key=key)):
                new_hash = hash(text, i)
                key = i
                if i == len(settings.LIST_KEY):
                    return new_hash, key
            else:
                return new_hash, key
    except Exception as e:
        raise Exception('Error at function hash_route_to_view_pdf_consent(): ' + str(e))
