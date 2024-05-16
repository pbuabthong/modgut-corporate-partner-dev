# Importing library
import psycopg
import os

# Building the database connection

connection = psycopg.connect(
        dbname="d_7",
        host = os.getenv('POSTGRES_HOST'),
        user = os.getenv('POSTGRES_USER'),
        password = os.getenv('DB_PASSWORD'),
        port="5432"
)
# Successfully connected to database

# Creating a cursor
cursor = connection.cursor()



# Executing SQL queries
cursor.execute("INSERT INTO partner_template (app_ver, gcp_instance_template_name) VALUES ('', '')")
datasets = cursor.fetchall()

for data in datasets:
    print(data)

# Closing the cursor
cursor.close()