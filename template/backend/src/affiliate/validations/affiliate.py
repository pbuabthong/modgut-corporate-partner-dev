from django.conf import settings

from affiliate.models import affiliate
from partner.models import partner

from app_utils.error import CustomErrorAsDict

import re


def validate_contact(email):
    email_pattern = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b")
    if email_pattern.search(email) is None:
        raise CustomErrorAsDict(
            {"error": "Invalid email address", "error_i18n": "invalidEmail"}
        )


def validate_name(name_en, name_th):
    if len(name_en) > 256 or len(name_th) > 256:
        raise CustomErrorAsDict(
            {
                "error": "Affiliate name is too long. Max 256 characters allowed.",
                "error_i18n": "tooLongAffiliateName",
            }
        )


def validate_duplicate(name_en, name_th, id=None):

    if id:
        affiliate_obj = affiliate.objects.get(id=id)

    # Check if name is duplicate
    existing_name_affiliate = None

    if id:
        # Check if name is duplicate on edit (Already has id)
        if affiliate_obj.name_en != name_en:
            existing_name_en = (
                affiliate.objects.filter(name_en=name_en).exclude(id=id).first()
            )
            if existing_name_en:
                existing_name_affiliate = existing_name_en.name_en
        if affiliate_obj.name_th != name_th:
            existing_name_th = (
                affiliate.objects.filter(name_th=name_th).exclude(id=id).first()
            )
            if existing_name_th:
                existing_name_affiliate = existing_name_th.name_th

    else:
        # Check if name is duplicate on create (No id)
        existing_name_en = affiliate.objects.filter(name_en=name_en).first()
        if existing_name_en:
            existing_name_affiliate = existing_name_en.name_en
        existing_name_th = affiliate.objects.filter(name_th=name_th).first()
        if existing_name_th:
            existing_name_affiliate = existing_name_th.name_th

    if existing_name_affiliate:
        raise CustomErrorAsDict(
            {
                "error": f"{existing_name_affiliate} already exists in the system.",
                "error_i18n": "duplicateAffiliateName",
                "info": existing_name_affiliate,
            }
        )


def validate_duplicate_in_list(affiliates):
    """
    Validate if the list of affiliates contains any duplicate names
    """
    affiliate_en_names = [affiliate["name_en"] for affiliate in affiliates]
    affiliate_th_names = [affiliate["name_th"] for affiliate in affiliates]
    same_length_en = len(affiliate_en_names) == len(set(affiliate_en_names))
    same_length_th = len(affiliate_th_names) == len(set(affiliate_th_names))
    if not same_length_en or not same_length_th:
        raise CustomErrorAsDict(
            {
                "error": "Duplicate affiliate names found in the list",
                "error_i18n": "duplicateAffiliateNameInList",
            }
        )


def validate_type(affiliate_type):
    if affiliate_type not in [item[1] for item in affiliate.TYPE_OF_AFFILIATES]:
        raise CustomErrorAsDict(
            {
                "error": "Invalid affiliate type",
                "error_i18n": "invalidAffiliateType",
                "info": affiliate_type,
            }
        )


def validate_affiliate(data):
    try:
        if "id" in data.keys():
            # Check if name is duplicate on edit (Already has id)
            validate_duplicate(data["name_en"], data["name_th"], data["id"])
        else:
            # Check if name is duplicate on create (No id)
            validate_duplicate(data["name_en"], data["name_th"])
        validate_name(data["name_en"], data["name_th"])
        validate_type(data["type"])

    except CustomErrorAsDict as e:
        raise e

    except Exception as e:
        raise CustomErrorAsDict({"error": str(e), "error_i18n": "invalidAffiliate"})
