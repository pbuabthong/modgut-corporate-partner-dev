from app_utils.error import ValidationError
from .utils import check_existing_hn

def validate_customer_data(data, affiliate_id):
    """
    Validate customer data
    @param data     The data to be validated
    """
    # Check if HN is valid
    if not validate_hn_format(data['hn']):
        raise ValidationError('Invalid HN format')
    if not check_existing_hn(data['hn'], affiliate_id):
        raise ValidationError('HN is already used')
    # TODO: Check if identification_card_number is valid

def validate_hn_format(hn):
    """
    Validate HN format
    @param hn   The HN to be validated
    """
    # Check if HN is valid
    if len(hn) != 10:
        return False
    return True
