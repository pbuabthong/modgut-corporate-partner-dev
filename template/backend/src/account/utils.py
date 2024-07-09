from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.contrib.auth import get_user_model

from account.models import user_display_role

import six

User = get_user_model()

MODGUT_ROLES = ["Super Super Admin"]
S1_RESERVED_ROLES = MODGUT_ROLES + ["Super Admin"]
ADMIN_UNIT_ROLES = ["Admin"]
AFFILIATE_ROLES = ["Site Admin", "Doctor", "Nurse"]

ADMIN_ROLES = S1_RESERVED_ROLES + ADMIN_UNIT_ROLES
PARTNER_ROLES = ADMIN_UNIT_ROLES + AFFILIATE_ROLES
SYSTEM_ROLES_PRIORITY = S1_RESERVED_ROLES + ADMIN_UNIT_ROLES + AFFILIATE_ROLES


class TokenGenerator(PasswordResetTokenGenerator):
    def _make_hash_value(self, user, timestamp):
        return six.text_type(user.pk) + six.text_type(timestamp)


generate_token = TokenGenerator()


def generate_username(first_name, last_name):
    """
    Generate username from id, first_name and last_name
    """
    username = f"{first_name}_{last_name[0]}"
    users = User.objects.filter(username__contains=username)
    return f"{username}_{str(len(users)).zfill(3)}" if users else username


def generate_username_from_email(email):
    """
    Generate username from email
    """
    username = email.split("@")[0]
    users = User.objects.filter(username__contains=username)
    return f"{username}_{str(len(users)).zfill(3)}" if users else username


def get_role_maximum_accounts(
    system_role, partner_obj, affiliate_obj=None, only_available=False
):
    """
    Get maximum number of accounts for each role,
    or get available number of accounts for each role if `only_available` is True
    """
    if system_role == "Super Super Admin":
        maximum = 1
    if system_role == "Super Admin":
        maximum = partner_obj.max_super_admin
    elif system_role == "Admin":
        maximum = partner_obj.max_admin
    elif system_role == "Site Admin":
        maximum = affiliate_obj.max_site_admin if affiliate_obj else 0
    elif system_role == "Doctor":
        maximum = affiliate_obj.max_doctor if affiliate_obj else 0
    elif system_role == "Nurse":
        maximum = affiliate_obj.max_nurse if affiliate_obj else 0
    else:
        maximum = 0

    if only_available:
        if system_role in ADMIN_UNIT_ROLES:
            current_number_of_accounts = user_display_role.objects.filter(
                display_role__role__name=system_role,
                user__partner=partner_obj,
                user__is_active=True,
            ).count()
        else:
            current_number_of_accounts = user_display_role.objects.filter(
                display_role__role__name=system_role,
                user__partner=partner_obj,
                user__affiliate=affiliate_obj,
                user__is_active=True,
            ).count()
        maximum = maximum - current_number_of_accounts
        maximum = maximum if maximum >= 0 else 0

    return maximum


def get_display_roles(account):
    return list(map(lambda r: r["display_role"], account["roles"]))


def get_system_roles(account):
    return list(map(lambda r: r["system_role"], account["roles"]))


def format_roles_object(role_qs):
    """
    Format to list of object { 'display_role': r[0],'system_role': r[1] }
    """
    return list(
        map(lambda r: {"display_role": r[0], "system_role": r[1]}, list(role_qs))
    )


def is_exactly_doctor(account_query):
    """
    Check if account queryset is only doctor
    """
    account_role_objs = user_display_role.objects.filter(user_id=account_query.id)
    has_one_role = account_role_objs.count() == 1
    is_doctor = account_role_objs.filter(display_role__role__name="Doctor").exists()
    return has_one_role and is_doctor


def is_exactly_ssa(account_system_roles):
    """
    Check if account system roles is only super super admin
    @param account_system_roles: list of account system roles
    @return boolean
    """
    return (
        len(account_system_roles) == 1
        and account_system_roles[0] == "Super Super Admin"
    )

def is_identified_as_ssa_account(account_user_obj):
    """
    Check if account user object is super super admin
    """
    all_identified_as_admin = account_user_obj.is_superuser and account_user_obj.is_staff and account_user_obj.belong_admin_unit
    return all_identified_as_admin

def check_permission(user, permissions):
    """
    Check if user has any of the specified permissions
    """
    user_permissions = list(user.get_all_permissions())
    for perm in permissions:
        if perm in user_permissions:
            return True
    return False


def has_higher_role(base_account, target_account):
    """
    Check if base_user has higher role than target_user
    (The lower the index, the higher the role priority)
    """
    base_roles = get_system_roles(base_account)
    target_roles = get_system_roles(target_account)
    base_priority = [SYSTEM_ROLES_PRIORITY.index(r) for r in base_roles]
    target_priority = [SYSTEM_ROLES_PRIORITY.index(r) for r in target_roles]
    return min(base_priority) < min(target_priority)
