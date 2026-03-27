import mysql.connector
from mysql.connector import Error

class DatabaseHelper:
    def __init__(self):
        # Database connection credentials
        self.host = 'localhost'
        self.database = 'sdet_test_db'
        self.user = 'root'
        self.password = 'rittu2004@' # <-- Update this to your Workbench password
        self.connection = None

    def connect(self):
        """Establishes a connection to the local MySQL database."""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password
            )
            if self.connection.is_connected():
                return self.connection
        except Error as e:
            print(f"Database Connection Error: {e}")
            return None

    def execute_query(self, query):
        """Executes a SELECT query and returns the fetched rows."""
        if self.connection and self.connection.is_connected():
            # dictionary=True returns rows as Python dictionaries, which are easier to test
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query)
            result = cursor.fetchall()
            cursor.close()
            return result
        return None

    def close(self):
        """Safely closes the database connection."""
        if self.connection and self.connection.is_connected():
            self.connection.close()