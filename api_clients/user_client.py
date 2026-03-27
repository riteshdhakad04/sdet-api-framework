import requests

class UserClient:
    def __init__(self):
        # In a real job, this would be your company's staging environment URL
        # We are using a local URL placeholder for your framework architecture
        self.base_url = "http://localhost:5000/api"

    def create_user(self, name, email):
        """Sends a POST request to create a new user."""
        url = f"{self.base_url}/users"
        payload = {
            "name": name,
            "email": email
        }
        # In a real scenario, this sends the data to the API
        # response = requests.post(url, json=payload)
        # return response
        
        # For demonstration purposes in your code, we'll return a mock dictionary
        # so you can see how the framework handles the data.
        return {"status_code": 201, "json": {"message": "User created successfully", "email": email}}