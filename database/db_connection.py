import mysql.connector
from database.db_config import DB_CONFIG


def create_connection():
    """
    Create and return MySQL database connection.
    """

    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"]
        )

        if connection.is_connected():
            print("Database connection successful.")

        return connection

    except mysql.connector.Error as error:
        print(f"Error connecting to MySQL: {error}")
        return None