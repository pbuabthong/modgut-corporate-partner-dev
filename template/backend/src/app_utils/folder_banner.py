# import
import os, logging
from django.conf import settings

# create folder function
def make_directory(partner_domain_slug, affiliates):
    # create folder for partner
    partner_dir = os.path.join(settings.FILESTORE_PATH, partner_domain_slug)
    if not os.path.exists(partner_dir):
        raise Exception(f"Partner directory ({partner_dir}) doesn't exist.")

    else:
        # create folder for affiliate
        for aff in affiliates:
            affiliate_dir = os.path.join(partner_dir, aff)
            if not os.path.exists(affiliate_dir):
                os.mkdir(affiliate_dir)
                logging.info(f"The directory '{affiliate_dir}' is created.")
            
            else:
                logging.info(f"The directory '{affiliate_dir}' is exist.")

# main function
def main(partner_domain_slug, affiliates):
    """
    parameters
    1. partner_domain_slug      str         a partner domain slug
    2. affiliates               list        a list of new affiliates id
    3. only_affiliate           boolean
    """
    # make partner and affiliates  directory
    try:
        make_directory(partner_domain_slug, affiliates)
    
    except Exception as e:
        logging.error(f"Can't create directory for affiliate(s). {e}")