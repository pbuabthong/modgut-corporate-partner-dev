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
                "error": "ชื่อหน่วยงานย่อยต้องไม่เกิน 256 ตัวอักษร",
                "error_i18n": "tooLongAffiliateName",
            }
        )


def validate_duplicate(id, name_en, name_th):
    partner_obj = partner.objects.get(id=settings.PARTNER_ID)
    affiliate_obj = affiliate.objects.get(id=id)

    # Check if name is duplicate
    existing_name_affiliate = None
    if affiliate_obj.name_en != name_en:
        existing_name_ens = affiliate.objects.filter(
            name_en=name_en, partner=partner_obj
        ).exclude(id=id)
        if len(existing_name_ens):
            existing_name_affiliate = existing_name_ens.name_en

    if affiliate_obj.name_th != name_th:
        existing_name_ths = affiliate.objects.filter(
            name_th=name_th, partner=partner_obj
        ).exclude(id=id)
        if len(existing_name_ths):
            existing_name_affiliate = existing_name_ths.name_th

    if len(existing_name_affiliate):
        raise CustomErrorAsDict(
            {
                "error": f"{existing_name_affiliate} already exists in the system. Please use a different name.",
                "error_i18n": "duplicateAffiliateName",
                "info": existing_name_affiliate,
            }
        )


def validate_type(hos_type):
    if hos_type not in [item[1] for item in affiliate.TYPE_OF_AFFILIATES]:
        raise CustomErrorAsDict(
            {"error": "Invalid affiliate type", "error_i18n": "invalidAffiliateType"}
        )


def validate_affiliate(data):
    try:
        validate_duplicate(data["id"], data["name_en"], data["name_th"])
        validate_name(data["name_en"], data["name_th"])
        validate_type(data["type"])

    except CustomErrorAsDict as e:
        raise CustomErrorAsDict(e)

    except Exception as e:
        raise CustomErrorAsDict({"error": str(e), "error_i18n": "invalidAffiliate"})
