import mysql.connector
from mysql.connector import Error

def get_connection():
    """
    Establishes a connection to the MySQL database.
    Returns:
        connection: A MySQL connection object if successful, or None if the connection fails.
    """
    # Database configuration details
    # You can change these values to match your local MySQL settings (e.g. your MySQL password)
    db_host = "localhost"
    db_user = "root"
    db_password = "password"  # Replace with your MySQL Workbench password
    db_name = "healthcare_db"

    try:
        # Attempt to establish a connection using the configuration values
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_password,
            database=db_name
        )
        
        # If connection is successful, return the connection object
        if connection.is_connected():
            return connection

    except Error as e:
        # If an error occurs (wrong password, server offline, etc.), print a friendly message
        print("\n[Error] Could not connect to the database!")
        print(f"Details: {e}")
        print("Please check if MySQL Server is running and your credentials in 'db_connection.py' are correct.\n")
        return None
