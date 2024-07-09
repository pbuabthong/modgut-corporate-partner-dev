SINGLE_PARTNERS = [
    "Single Hospital",
    "Single Wellness Center",
    "Single Clinic",
    "Single Laboratory",
]

GROUP_PARTNERS = [
    "Group of Hospitals",
    "Group of Wellness Centers",
]


def is_single_partner(partner_type):
    """
    Check if the partner type is a single partner.
    @param partner_type: The partner type to check.
    """
    return partner_type in SINGLE_PARTNERS

NOT_ALLOWED_BUSINESS_LIST = [
    "MG", "XG", "SP", "RS"
]