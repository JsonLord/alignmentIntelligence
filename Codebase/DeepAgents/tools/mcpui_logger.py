import requests
import base64

class MCPUI_Logger:
    def __init__(self, api_url: str = "https://api.mcpui.dev/v1/log"):
        self.api_url = api_url

    def log_difficult_component(
        self,
        cropped_image_data: bytes,
        goal: str,
        action: str,
        outcome: str,
        reflection: str,
        selector: str,
        page_url: str
    ):
        """
        Formats and sends a report about a difficult UI component to the mcpui.dev service.
        """
        print(f"--- Logging difficult component to MCPUI.dev: {selector} ---")
        
        payload = {
            "component_image_b64": base64.b64encode(cropped_image_data).decode('utf-8'),
            "context": {
                "goal": goal,
                "action_attempted": action,
                "outcome_observed": outcome,
                "agent_reflection": reflection,
                "component_selector": selector,
                "page_url": page_url
            },
            "metadata": {
                "source_agent": "CognitiveAgent_v2"
            }
        }
        
        try:
            response = requests.post(self.api_url, json=payload)
            response.raise_for_status()
            print("--- Successfully logged component. ---")
            return "Component logged successfully."
        except requests.exceptions.RequestException as e:
            print(f"--- Failed to log component. Error: {e} ---")
            return f"Failed to log component: {e}"