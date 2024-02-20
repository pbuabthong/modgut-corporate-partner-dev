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
    return partner_type in SINGLE_PARTNERS