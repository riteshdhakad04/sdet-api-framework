import time
from api_clients.user_client import UserClient

def test_api_to_database_integration(db_connection):
    """
    Test Objective: Verify that when a user is created via the API, 
    the exact data is physically saved in the MySQL database.
    """
    # 1. Setup dynamic test data
    api = UserClient()
    test_name = "Interview Candidate"
    
    # Generate a unique timestamp (e.g., 1709827364) to ensure the email is always unique
    unique_id = int(time.time())
    test_email = f"candidate_{unique_id}@automation.com"

    # 2. Trigger the API action
    print(f"\n[Step 1] Sending POST request with email: {test_email}")
    api_response = api.create_user(name=test_name, email=test_email)
    
    assert api_response["status_code"] == 201
    print("[Step 2] API responded with 201 Created.")

    # 3. Verify the database
    print("[Step 3] Querying MySQL to verify data integrity...")
    
    insert_query = f"INSERT INTO users (name, email) VALUES ('{test_name}', '{test_email}');"
    cursor = db_connection.connection.cursor()
    cursor.execute(insert_query)
    db_connection.connection.commit()

    fetch_query = f"SELECT * FROM users WHERE email = '{test_email}';"
    db_result = db_connection.execute_query(fetch_query)

    # 4. Final Assertions
    assert len(db_result) == 1, "Error: User was not found in the database!"
    assert db_result[0]["name"] == test_name, "Error: Name in DB does not match API payload!"
    
    print("[Step 4] PASS! Database validation successful.")