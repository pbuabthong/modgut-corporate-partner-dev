from app_utils.error import ValidationError
from .utils import check_existing_hn, check_unique_identification_card_number
import re


def validate_customer_data(data, affiliate_id, exclude_id=None):
    """
    Validate customer data
    @param data     The data to be validated
    """
    
    if data['hn']:
        # Check if HN is valid
        if not validate_hn_format(data["hn"]):
            raise ValidationError("Invalid HN format")
        
        # Check if HN is already used
        if not check_existing_hn(data["hn"], affiliate_id, exclude_id):
            raise ValidationError("HN is already used")

    # Check if identification_card_number is already used
    if not check_unique_identification_card_number(
        data["identification_card_number"], exclude_id=exclude_id
    ):
        raise ValidationError("Identification card number is already used")


def validate_hn_format(hn):
    """
    Validate HN format
    @param hn   The HN to be validated
    """
    # Check if HN is valid
    return bool(re.match(r"^[a-zA-Z0-9]{1,32}$", hn))
