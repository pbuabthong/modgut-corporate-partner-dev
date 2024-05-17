import psycopg2
from psycopg2 import OperationalError, DatabaseError
import os

try:
    # Parsing the environment variables
    host = os.getenv("POSTGRES_HOST")
    port = 5432
    dbname = 'd_7'
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    INSTANCE_LIST = os.getenv("INSTANCE_LIST")
    # Reading value from version.txt
    # with open('template/frontend/public/version.txt', 'r') as file:
    version = os.getenv("APP_VERSION")
    template = os.getenv("NEW_TEMPLATE_NAME")

    # Printing the version
    print("Version from version.txt:", version)
    print("Version in gcp:", template)

    # Parsing the values
    app_ver = f'{version}'
    major, minor, patch = version.split('.')
    gcp_instance_template_name = f'template-v{major}-{minor}-{patch}'
    format_instance_list = [instance for instance in INSTANCE_LIST.split(' ') if instance]
    print("Instance List that will be updated:", format_instance_list)
    try:
        # Establishing the connection with a context manager
        with psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port) as connection:
            # Creating a cursor with a context manager
            with connection.cursor() as cursor:
                
                # 1. Inserting a new row in partner_partner_template
                cursor.execute(
                    "INSERT INTO partner_partner_template (app_ver, gcp_instance_template_name, created_at, updated_at) VALUES (%s, %s, NOW(), NOW())",
                    (app_ver, gcp_instance_template_name)
                )

                # 2. Updating app_ver in partner_partner table using a loop
                for instance_name in INSTANCE_LIST:

                    # Constructing UPDATE query for partner_partner table
                    update_query = """
                        UPDATE partner_partner
                        SET app_ver = %s
                        WHERE vm_name = %s
                    """

                    # Executing the UPDATE query for each instance
                    cursor.execute(update_query, (app_ver, instance_name))

                # Committing the entire transaction after all updates
                connection.commit()
                
                print(f"Inserted 1 row in partner_partner_template and updated {cursor.rowcount} rows in partner_partner successfully.")

    except OperationalError as e:
        print(f"Operational error occurred: {e}")

    except DatabaseError as e:
        print(f"Database error occurred: {e}")

except Exception as e:
    print("An error occurred:", str(e))