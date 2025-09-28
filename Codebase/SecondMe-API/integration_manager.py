from .secondme_client import SecondMeClient

class IntegrationManager:
    """
    Manages the integration of trained personas into applications.
    """
    def __init__(self, client=None):
        """
        Initializes the manager with a SecondMeClient instance.
        """
        self.client = client if client else SecondMeClient()

    def get_persona_interaction(self, persona_id, query, memory_retrieval=True, system_prompt="", temperature=0.7):
        """
        Interacts with a trained persona by sending a query.
        Assumes a GET or POST endpoint like /api/personas/{persona_id}/chat.
        """
        if not persona_id:
            print("Invalid persona ID.")
            return None

        endpoint = f"/api/personas/{persona_id}/chat"
        chat_config = {
            "query": query,
            "memory_retrieval": memory_retrieval,
            "system_prompt": system_prompt,
            "temperature": temperature
        }
        response = self.client.post(endpoint, data=chat_config)
        return response
