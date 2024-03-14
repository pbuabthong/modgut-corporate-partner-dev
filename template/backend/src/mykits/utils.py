def get_accepted_biz_dis(partner):
    """
    Get the accepted businesses and distributors of a partner.
    @param partner: Partner object to get the accepted businesses and distributors.
    """

    # If partner is not provided, return empty list.
    if not partner:
        return {"businesses": [], "distributors": []}

    # Get the accepted businesses and distributors of the partner.
    accepted_list = partner.accepted_test_kits
    businesses = list(map(lambda x: x["business"], accepted_list))
    distributors = list(map(lambda x: x["distributor"], accepted_list))

    return {"businesses": businesses, "distributors": distributors}
