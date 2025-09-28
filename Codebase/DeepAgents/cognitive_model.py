# cognitive_model.py

MAX_CLUTTER_PENALTY_ATTENTION = 25 # The max points of 'attention' that can be lost to a very cluttered screen.

class PersonaState:
    def __init__(self):
        self.resource_vector = {"attention": 100.0} # Starting with 100 attention

    def update_resources(self, cost_vector: dict):
        for resource, value in cost_vector.items():
            if resource in self.resource_vector:
                self.resource_vector[resource] += value

    def apply_cognitive_load_from_clutter(self, clutter_score: float):
        """
        Applies an immediate resource cost to the 'attention' pool based on
        the visual clutter of the environment.
        """
        # The penalty is proportional to the clutter score
        attention_cost = clutter_score * MAX_CLUTTER_PENALTY_ATTENTION
        
        if attention_cost > 0:
            print(f"--- Cognitive Load Detected: Applying attention tax of {attention_cost:.2f} due to clutter. ---")
            cost_vector = {"attention": -attention_cost}
            self.update_resources(cost_vector)
