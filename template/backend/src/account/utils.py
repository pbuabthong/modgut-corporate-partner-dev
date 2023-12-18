from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.contrib.auth import get_user_model

import six

User = get_user_model()

MODGUT_ROLES = ['Super Super Admin']
S1_RESERVED_ROLES = MODGUT_ROLES + ['Super Admin']
ADMIN_UNIT_ROLES = ['Admin']
AFFILIATE_ROLES = ['Site Admin', 'Doctor', 'Nurse']

ADMIN_ROLES = S1_RESERVED_ROLES + ADMIN_UNIT_ROLES
PARTNER_ROLES = ADMIN_UNIT_ROLES + AFFILIATE_ROLES
SYSTEM_ROLES_PRIORITY = S1_RESERVED_ROLES + ADMIN_UNIT_ROLES + AFFILIATE_ROLES

class TokenGenerator(PasswordResetTokenGenerator):
    def _make_hash_value(self, user, timestamp):
        return six.text_type(user.pk)+six.text_type(timestamp)

generate_token = TokenGenerator()

def generate_username(first_name, last_name):
    """
    Generate username from id, first_name and last_name
    """
    username = f"{first_name}_{last_name[0]}"
    users = User.objects.filter(username__contains=username)
    return f"{username}_{str(len(users)).zfill(3)}" if users else username

def get_role_maximum_accounts(system_role, partner_obj, affiliate_obj=None):
    """
    Get maximum number of accounts for each role
    """
    if system_role == 'Super Admin':
        maximum = partner_obj.max_super_admin
    elif system_role == 'Admin':
        maximum = partner_obj.max_admin
    elif system_role == 'Site Admin':
        maximum = affiliate_obj.max_site_admin if affiliate_obj else 0
    elif system_role == 'Doctor':
        maximum = affiliate_obj.max_doctor if affiliate_obj else 0
    elif system_role == 'Nurse':
        maximum = affiliate_obj.max_nurse if affiliate_obj else 0
    else:
        maximum = -1

    return maximum

def get_display_roles(account):
    return list(map(lambda r: r['display_role'], account['roles']))

def get_system_roles(account):
    print(account['roles'])
    return list(map(lambda r: r['system_role'], account['roles']))

def format_roles_object(role_qs):
    """
    Format to list of object { 'display_role': r[0],'system_role': r[1] }
    """
    return list(map(lambda r: { 'display_role': r[0],'system_role': r[1] }, list(role_qs)))