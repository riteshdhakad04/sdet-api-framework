import pytest
from utils.db_helper import DatabaseHelper

@pytest.fixture(scope="session")
def db_connection():
    """This runs once before all tests: Connects to the database."""
    db = DatabaseHelper()
    db.connect()
    
    yield db  # This hands the connection to your tests
    
    # This runs after all tests finish: Closes the database securely
    db.close()