PARTNER_REPORT_READY_STATUSES = ["Complete Order", "Successful Report"]


def get_accepted_biz_dis(partner, specific_business=None):
    """
    Get the accepted businesses and distributors of a partner.
    @param partner: Partner object to get the accepted businesses and distributors.
    """

    # If partner is not provided, return empty list.
    if not partner:
        return {"businesses": [], "distributors": []}

    # Get the accepted businesses
    accepted_list = partner.accepted_test_kits
    businesses = list(map(lambda x: x["business"], accepted_list))

    # Get the accepted distributors
    # If specific business is provided, get the accepted distributors of that business.
    # Otherwise, get the accepted distributors of all businesses.
    if specific_business:
        distributors = list(
            map(
                lambda x: x["distributor"],
                filter(lambda x: x["business"] == specific_business, accepted_list),
            )
        )
    else:
        distributors = list(map(lambda x: x["distributor"], accepted_list))

    return {"businesses": businesses, "distributors": distributors}
