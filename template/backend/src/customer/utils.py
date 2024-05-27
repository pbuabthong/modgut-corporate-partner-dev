from typing import List, Dict

def group_by_partner_id(data: List[Dict]) -> List[Dict]:
    result = []
    partner_map = {}

    # Iterate through the data
    for obj in data:
        partner_id = obj['partner_id']
        affiliate_id = obj['id']

        # If the partner_id doesn't exist in the dictionary, create a new entry
        if partner_id not in partner_map:
            partner_map[partner_id] = []

        # Add the affiliate_id to the existing list for the partner_id
        partner_map[partner_id].append(affiliate_id)

    # Convert the dictionary to the desired list of dictionaries
    for partner_id, affiliate_ids in partner_map.items():
        result.append({'partner_id': partner_id, 'affiliate_ids': affiliate_ids})

    return result