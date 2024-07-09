from django.contrib.auth import get_user_model
from sesame.utils import get_token

User = get_user_model()

ALLOW_SSA_EMAIL_DOMAINS = ['modgut.co.th', 'thaibiogenix.com', 'aideta.com']

def generate_token_from_uid(uid):
    user = User.objects.get(id=uid)
    return get_token(user)


def check_active_user(user):
    # False, if user is not active
    if not user.is_active:
        return False
    if user.affiliate:
        # Depending on affiliate active status if user not belong to admin unit, otherwise True
        return user.affiliate.is_active if not user.belong_admin_unit else True
    # True, if user is active and not belong to any affiliate
    return True
