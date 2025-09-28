import requests
import datetime
import uuid
import os

class GraphitiManager:
    def __init__(self, api_url: str):
        self.api_url = api_url
        self.session_id = str(uuid.uuid4())
        log_dir = os.path.join(os.path.dirname(__file__), "logs")
        os.makedirs(log_dir, exist_ok=True)
        self.protocol_filename = os.path.join(log_dir, f"protocol_session_{self.session_id}.log")

    def log_to_protocol(self, agent_type: str, thought: str):
        """Logs a thought to the session's protocol file."""
        with open(self.protocol_filename, "a") as f:
            timestamp = datetime.datetime.now().isoformat()
            f.write(f"[{timestamp}] [{agent_type}]: {thought}\n")

    def add_node(self, node_type: str, content: dict, parent_id: str = None):
        """Adds a new node (thought, action, vision) to the graph."""
        payload = {"type": node_type, "content": content}
        # Simplified: in a real scenario, you'd add edge creation logic
        # to link this node to a parent (e.g., the previous thought).
        response = requests.post(f"{self.api_url}/nodes", json=payload)
        return response.json()

    def add_thought(self, agent_type: str, thought: str, parent_id: str = None):
        """Logs a thought from either the long-term or short-term planner."""
        self.log_to_protocol(agent_type, thought)
        content = {"agent": agent_type, "text": thought}
        return self.add_node("Thought", content, parent_id)

    def add_vision_summary(self, summary: str, image_ref: str, parent_id: str = None):
        """Logs what the vision model saw."""
        content = {"summary": summary, "image_reference": image_ref}
        return self.add_node("Vision", content, parent_id)

    def add_action(self, tool: str, command: dict, result: str, parent_id: str = None):
        """Logs a performed action and its outcome."""
        content = {"tool": tool, "command": command, "result": result}
        return self.add_node("Action", content, parent_id)

    def get_contextual_summary(self, max_nodes: int = 5) -> str:
        """Retrieves a summary of the last few events to provide context."""
        # In a real implementation, you would query the graph for the
        # most recent and relevant nodes.
        # For now, this is a placeholder.
        return "You are on the login page. You previously saw a username field, a password field, and a submit button."
