from django.conf import settings

import os, logging

from time import sleep

from app_utils.encrypt_pdf import encrypt_pdf

logging = logging.getLogger(__name__)

PROJECT_DIR = settings.BASE_DIR
LIST_PROTECTED_PDF_PWD = settings.LIST_PROTECTED_PDF_PWD

def system_process_and_encrypt_pdf(real_path, folder_name, customer_id, owner_pwd):
    pdf_file_name = real_path.split("/")[2]
    logging.info('{} is using "{}" for encryption.'.format(pdf_file_name, owner_pwd))
    consent_file = os.path.join(PROJECT_DIR, f"protected/client/{real_path}")
    renamed_consent_file = os.path.join(
        PROJECT_DIR,
        f"protected/client/u_{format(customer_id, '08d')}/{folder_name}/renamed.pdf",
    )
    protected_file = os.path.join(
        PROJECT_DIR,
        f"protected/client/u_{format(customer_id, '08d')}/{folder_name}/{pdf_file_name}",
    )

    os.rename(consent_file, renamed_consent_file)
    encrypt_pdf(renamed_consent_file, owner_pwd, protected_file)

    max_attempts = 5
    attempts = 0
    while attempts < max_attempts:
        try:
            os.remove(renamed_consent_file)
            break
        except PermissionError:
            attempts += 1
            sleep(1)  # Wait for 1 second before trying again
        except Exception as e:
            logging.error(f"Error removing file: {e}")
            break
