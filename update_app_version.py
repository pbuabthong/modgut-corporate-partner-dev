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
    print("INSTANCE_LIST:", INSTANCE_LIST)
    print(INSTANCE_LIST.split(' '))
    print(type(INSTANCE_LIST))
    # try:
    #     # Establishing the connection with a context manager
    #     with psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port) as connection:
    #         # Creating a cursor with a context manager
    #         with connection.cursor() as cursor:

    #             # Executing SQL query with parsed values
    #             cursor.execute("INSERT INTO partner_partner_template (app_ver, gcp_instance_template_name, created_at, updated_at) VALUES (%s, %s, NOW(), NOW())", (app_ver, gcp_instance_template_name))

    #             # Committing the transaction
    #             connection.commit()

    #             # Checking if the data is inserted properly
    #             if cursor.rowcount > 0:
    #                 print("Data inserted successfully")
    #             else:
    #                 print("Data insertion failed")

    # except OperationalError as e:
    #     print(f"Operational error occurred: {e}")

    # except DatabaseError as e:
    #     print(f"Database error occurred: {e}")

except Exception as e:
    print("An error occurred:", str(e))