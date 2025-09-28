import requests

class SecondMeClient:
    """
    A client for interacting with the SecondMe API.
    Handles HTTP requests and responses.
    """
    def __init__(self, base_url="http://localhost:8000"):
        """
        Initializes the client with the API base URL.
        """
        self.base_url = base_url.rstrip('/')

    def check_health(self):
        """
        Checks the health of the API.
        Assumes a GET /api/health endpoint.
        """
        try:
            response = requests.get(f"{self.base_url}/api/health")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API health check failed: {e}")
            return None

    def get(self, endpoint, params=None):
        """
        Makes a GET request to a specified endpoint.
        """
        try:
            response = requests.get(f"{self.base_url}{endpoint}", params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"GET request to {self.base_url}{endpoint} failed: {e}")
            return None

    def post(self, endpoint, data=None, files=None):
        """
        Makes a POST request to a specified endpoint.
        Can handle both JSON data and file uploads.
        """
        try:
            response = requests.post(f"{self.base_url}{endpoint}", json=data, files=files)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"POST request to {self.base_url}{endpoint} failed: {e}")
            if 'response' in locals() and response:
                print(f"Error response: {response.text}")
            return None
