import os
from dotenv import load_dotenv
import psycopg2
from psycopg2 import OperationalError, DatabaseError

# Load environment variables from the .env file
load_dotenv()

try:
    # Reading value from environment variables
    PARTNER_ID = os.getenv("PARTNER_ID")
    host = os.getenv("POSTGRES_HOST")
    port = 5432
    dbname = 'd_7'
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")

    try:
        with open("/opt/partner-template-web/template/frontend/public/version.txt", "r") as file:
            app_ver = file.read().strip()
    except Exception as e:
        print("An error occurred:", str(e))

    # Printing the version from version.txt and the version in gcp
    print("Version from version.txt:", app_ver)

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
                        SET app_ver = %s
                        WHERE id = %s
                    """

                    # Executing the UPDATE query for each instance
                    cursor.execute(update_query, (app_ver, PARTNER_ID))

                    # Committing the entire transaction after all updates
                    connection.commit()
                    
                    print(f"Update app_ver of partner id: {PARTNER_ID} to version {app_ver} from startup script.")
    except OperationalError as e:
        print(f"Operational error occurred: {e}")

    except DatabaseError as e:
        print(f"Database error occurred: {e}")

except Exception as e:
    print("An error occurred:", str(e))