import psycopg2
from psycopg2 import OperationalError, DatabaseError
import os, sys
from dotenv import load_dotenv
# Load environment variables from the .env file
load_dotenv()

def update_app_version_pipeline(INSTANCE_LIST, app_ver, gcp_instance_template_name):
    try:
        # Reading value from environment variables
        host = os.getenv("POSTGRES_HOST")
        port = 5432
        dbname = 'd_7'
        user = os.getenv("POSTGRES_USER")
        password = os.getenv("POSTGRES_PASSWORD")
        
        print("Instance List:", INSTANCE_LIST)
        print("App Version:", app_ver)
        print("GCP Instance Template Name:", gcp_instance_template_name)

        # Initializing the count variables
        inserted_count = 0
        updated_count = 0

        # Formatting the instance list
        format_instance_list = [instance for instance in INSTANCE_LIST.split(' ') if instance]
        print("Instance List that will be updated:", format_instance_list)
        try:
            # Establishing the connection with a context manager
            with psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port) as connection:
                # Creating a cursor with a context manager
                with connection.cursor() as cursor:
                    
                    # 1. Inserting a new row in partner_partner_template table
                    cursor.execute(
                        "INSERT INTO partner_partner_template (app_ver, gcp_instance_template_name, created_at, updated_at) VALUES (%s, %s, NOW(), NOW())",
                        (app_ver, gcp_instance_template_name)
                    )
                    inserted_count += cursor.rowcount

                    # 2. Updating app_ver in partner_partner table using a loop
                    for instance_name in format_instance_list:

                        # Constructing UPDATE query for partner_partner table
                        update_query = """
                            UPDATE partner_partner
                            SET app_ver = %s, version_updated_at = NOW()
                            WHERE vm_name = %s
                        """

                        # Executing the UPDATE query for each instance
                        cursor.execute(update_query, (app_ver, instance_name))
                        updated_count += cursor.rowcount

                    # Committing the entire transaction after all updates
                    connection.commit()
                    
                    print(f"Inserted {inserted_count} row in partner_partner_template and updated {updated_count} rows in partner_partner successfully.")

        except OperationalError as e:
            print(f"Operational error occurred: {e}")

        except DatabaseError as e:
            print(f"Database error occurred: {e}")

    except Exception as e:
        print("An error occurred:", str(e))

if __name__ == "__main__":
    # Check if the correct number of command-line arguments are provided at least 4 arguments are required.
    if len(sys.argv) < 4:
        print("Not enough arguments provided. Please provide the instance list, app version, and GCP instance template name. This may occur if there is no instance to update.")
        sys.exit(1)
    
    # Initialize the instance list can be multiple instances dynamically up to the number of instances needed to update the app version 
    INSTANCE_LIST = []
    for i in range(1, len(sys.argv) - 2):
        INSTANCE_LIST.append(sys.argv[i])
    app_ver = sys.argv[-2]
    gcp_instance_template_name = sys.argv[-1]
    update_app_version_pipeline(INSTANCE_LIST, app_ver, gcp_instance_template_name)
