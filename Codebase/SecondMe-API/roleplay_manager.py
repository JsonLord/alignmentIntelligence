from .secondme_client import SecondMeClient

class RoleplayManager:
    """
    Manages the creation and management of roleplay apps for a persona.
    """
    def __init__(self, client=None):
        """
        Initializes the manager with a SecondMeClient instance.
        """
        self.client = client if client else SecondMeClient()

    def create_roleplay_app(self, persona_id, name, description, style):
        """
        Creates a new roleplay app for a given persona.
        """
        if not persona_id:
            print("Invalid persona ID.")
            return None

        endpoint = f"/api/personas/{persona_id}/roleplay_apps"
        roleplay_data = {
            "name": name,
            "description": description,
            "style": style
        }
        response = self.client.post(endpoint, data=roleplay_data)
        return response

    def get_roleplay_apps(self, persona_id):
        """
        Retrieves all roleplay apps for a given persona.
        """
        if not persona_id:
            print("Invalid persona ID.")
            return None

        endpoint = f"/api/personas/{persona_id}/roleplay_apps"
        response = self.client.get(endpoint)
        return response
