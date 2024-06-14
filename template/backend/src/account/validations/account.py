from django.conf import settings
from django.contrib.auth import get_user_model

from affiliate.models import affiliate
from account.models import user_display_role

from account.utils import (
    ADMIN_ROLES,
    PARTNER_ROLES,
    get_role_maximum_accounts,
    AFFILIATE_ROLES,
)

import re

from partner.models import partner

User = get_user_model()


def validate_name(name, name_type):
    type_of_name = {
        "first_name": "First Name",
        "middle_name": "Middle Name",
        "last_name": "Last Name",
    }[name_type]

    if name_type in ["first_name", "last_name"] and (
        name.strip() == "" or name is None
    ):
        raise ValueError(f"{type_of_name} should not be empty")

    if name is not None and len(name) > 150:

        raise ValueError(f"{type_of_name} should not exceed 150 characters")


def validate_contact(email, account_mobile, inter_call_code):
    email_pattern = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b")
    regex_thai_account_mobile = re.compile(r"(^([0-9]{9})$)")
    # Validate email and account mobile format
    if email and email_pattern.search(email) is None:
        raise ValueError("Invalid email format")
    if (
        account_mobile
        and inter_call_code == "Thailand +66"
        and regex_thai_account_mobile.search(account_mobile) is None
    ):
        raise ValueError("Invalid Thai account mobile format")


def validate_roles(roles):
    if len(roles) == 0:
        raise ValueError("Roles should not be empty")
    for role in roles:
        if role["system_role"] not in ADMIN_ROLES + PARTNER_ROLES:
            raise ValueError(f"Role {role['system_role']} is not a valid role")


def validate_affiliate(affiliate_id):
    if affiliate_id is None:
        return
    affiliates = affiliate.objects.filter(id=affiliate_id)
    if not len(affiliates):
        raise ValueError(f"Affiliate with id {affiliate_id} does not exist")


def validate_account_info(data):
    try:
        validate_name(data["first_name"], "first_name")
        validate_name(data["middle_name"], "middle_name")
        validate_name(data["last_name"], "last_name")
        validate_contact(data["email"], data["account_mobile"], data["inter_call_code"])
        validate_roles(data["roles"])
        validate_affiliate(data["affiliate_id"])
    except ValueError as e:
        raise e


def validate_maximum_accounts(number_of_new_accounts, system_role, affiliate_obj, is_active=True):
    """
    Validate limit number of account on each role.
    On inactive account, the limit is not applied.
    """

    # If account is inactive, return True (no limit applied)
    if not is_active:
        return True

    partner_obj = partner.objects.get(id=settings.PARTNER_ID)
    # Get current number of accounts
    if system_role in AFFILIATE_ROLES:
        # Count number of accounts that have the same role, partner, and affiliate
        if affiliate_obj:
            current_number_of_accounts = user_display_role.objects.filter(
                display_role__role__name=system_role,
                user__partner=partner_obj,
                user__affiliate=affiliate_obj,
                user__is_active=True,
            ).count()
        else:
            current_number_of_accounts = user_display_role.objects.filter(
                display_role__role__name=system_role,
                user__partner=partner_obj,
                user__is_active=True,
            ).count()
    else:
        # Count number of accounts that have the same role and partner
        current_number_of_accounts = user_display_role.objects.filter(
            display_role__role__name=system_role,
            user__partner=partner_obj,
            user__is_active=True,
        ).count()
    # Get maximum number of accounts
    maximum = get_role_maximum_accounts(system_role, partner_obj, affiliate_obj)
    return (
        True
        if maximum == -1
        else current_number_of_accounts + number_of_new_accounts <= maximum
    )
