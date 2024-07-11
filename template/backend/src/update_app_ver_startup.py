import os, requests, sys
from dotenv import load_dotenv
import psycopg2
from psycopg2 import OperationalError, DatabaseError

# Load environment variables from the .env file
load_dotenv()

S2_BEARER_TOKEN = os.getenv("S2_BEARER_TOKEN")
API_URL = "https://api.bitbucket.org/2.0/repositories/teerapong_lee/modgut_corporate_partner/pipelines"

try:
    # Reading value from environment variables
    PARTNER_ID = os.getenv("PARTNER_ID")
    host = os.getenv("POSTGRES_HOST")
    port = 5432
    dbname = 'd_7'
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")

    try:
        with open("/opt/partner-template-web/template/backend/src/app_version/version.txt", "r") as file:
            app_ver = file.read().strip()
    except Exception as e:
        print("An error occurred:", str(e))

    # Printing the version from version.txt and the version in gcp
    print("Version from version.txt:", app_ver)

    # Prepare data to send as a dictionary
    gcp_app_ver_format = app_ver.replace(".", "-")
    data = {
    "target": {
        "type": "pipeline_ref_target",
        "ref_type": "branch",
        "ref_name": "develop",
        "selector": {
        "type": "custom",
        "pattern": "label-vm"
        }
    },
    "variables": [
        {
        "key": "TARGET_VM_NAME",
        "value": sys.argv[1]
        },
        {
        "key": "APP_VERSION",
        "value": gcp_app_ver_format
        },
        {
        "key": "TEMPLATE_VERSION",
        "value": f"modgut-partner-template-v{gcp_app_ver_format}"
        }
    ]
    }

    # Set headers with Bearer token authorization
    headers = {"Authorization": f"Bearer {S2_BEARER_TOKEN}", "Content-Type": "application/json"}


    try:
        # Establishing the connection with a context manager
        with psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port) as connection:
            # Creating a cursor with a context manager
            with connection.cursor() as cursor:
                # Fetching the current app_ver from the partner_partner table
                select_query = """
                    SELECT app_ver
                    FROM partner_partner
                    WHERE id = %s
                """
                cursor.execute(select_query, (PARTNER_ID,))
                current_app_ver = cursor.fetchone()[0]

                # Checking if the current app_ver is the same as the one from version.txt
                if current_app_ver == app_ver:
                    print("App version is already up to date. No need to update")
                else:
                    print("App version needs to be updated.")
                    # Constructing UPDATE query for partner_partner table
                    update_query = """
                        UPDATE partner_partner
                        SET app_ver = %s, version_updated_at = NOW()
                        WHERE id = %s
                    """

                    # Executing the UPDATE query for each instance
                    cursor.execute(update_query, (app_ver, PARTNER_ID))

                    # Committing the entire transaction after all updates
                    connection.commit()
                    
                    print(f"Update app_ver of partner id: {PARTNER_ID} to version {app_ver} from startup script.")

                    # Send POST request
                    response = requests.post(API_URL, headers=headers, json=data)
                    print("RESPONSE: ", response)

    except requests.exceptions.RequestException as e:
        print(f"Request error occurred: {e}")

    except OperationalError as e:
        print(f"Operational error occurred: {e}")

    except DatabaseError as e:
        print(f"Database error occurred: {e}")

except Exception as e:
    print("An error occurred:", str(e))