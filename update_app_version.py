import os
from sqlalchemy import create_engine

def get_db_connection():
    host = os.getenv('POSTGRES_HOST')
    database = "d_7"
    user = os.getenv('POSTGRES_USER')
    password = os.getenv('DB_PASSWORD')  # Retrieve database password from environment variable
    conn_str = f'postgresql+psycopg2://{user}:{password}@{host}/{database}'
    try:
        # Create an engine instance
        alchemyEngine = create_engine(conn_str, pool_recycle=3600)
        # Connect to PostgreSQL server
        dbConnection = alchemyEngine.connect()
        return dbConnection
    except Exception as error:
        print(f"Error connecting to the database: {error}")
        return None

def update_app_version(dbConnection):
    try:
        # Get the current app version
        select_sql = "SELECT app_ver FROM public.partner_partner WHERE id = 1"
        result = dbConnection.execute(select_sql)
        current_version = result.fetchone()[0]
        print(f"Current app version: {current_version}")
        dbConnection.close()
        # Update the app version
    except Exception as error:
        print(f"Error updating data: {error}")

if __name__ == "__main__":
    # Get the database connection
    dbConnection = get_db_connection()
    if dbConnection is not None:
        # Update the app version in the database
        update_app_version(dbConnection)
        
        # Close the database connection
        dbConnection.close()
    else:
        print("No database connection available.")