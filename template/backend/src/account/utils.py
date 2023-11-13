from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.contrib.auth import get_user_model

from app_utils.role import ADMIN_UNIT_ROLES, AFFILIATE_ROLES

import six

User = get_user_model()

SYSTEM_ROLES_PRIORITY = ADMIN_UNIT_ROLES + AFFILIATE_ROLES

class TokenGenerator(PasswordResetTokenGenerator):
    def _make_hash_value(self, user, timestamp):
        return six.text_type(user.pk)+six.text_type(timestamp)

generate_token = TokenGenerator()

def generate_username(id, first_name, last_name):
    """
    Generate username from id, first_name and last_name
    """
    username = f"{first_name}_{last_name[0]}"
    user = User.objects.filter(username=username)
    return f"{username}_{id}" if user else username