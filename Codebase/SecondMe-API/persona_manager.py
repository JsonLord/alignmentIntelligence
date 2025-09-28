from .secondme_client import SecondMeClient

class PersonaManager:
    """
    Manages the creation and management of personas using the SecondMeClient.
    """
    def __init__(self, client=None):
        """
        Initializes the manager with a SecondMeClient instance.
        """
        self.client = client if client else SecondMeClient()

    def add_persona(self, persona_data):
        """
        Adds a new persona by making a POST request to the /api/personas endpoint.
        """
        response = self.client.post("/api/personas", data=persona_data)
        if response and response.get("id"):
            return response["id"]
        else:
            print(f"Failed to add persona. Response: {response}")
            return None
