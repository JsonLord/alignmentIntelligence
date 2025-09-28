import requests
from langchain.tools import BaseTool

class SecondMePlannerTool(BaseTool):
    name = "Persona-Driven Strategic Planner"
    description = "Use this tool to break down a complex user goal into a high-level, multi-step plan based on the user's core persona and memory. The output will be a list of steps."
    # Make sure your SecondMe API server is running at this address
    second_me_api_url = "https://harvesthealth-secondme-api.hf.space/api/kernel2/chat" 

    def _run(self, user_goal: str) -> str:
        prompt = f"""
        Based on my persona, memories, and unique way of thinking, create a strategic, high-level plan to achieve the following goal.
        Do not execute the steps, just create the plan. Your output must be a clear, numbered list of actionable steps.

        Goal: "{user_goal}"
        """
        
        try:
            response = requests.post(
                self.second_me_api_url,
                json={"messages": [{"role": "user", "content": prompt}]}
            )
            response.raise_for_status() # Raise an exception for bad status codes
            plan_text = response.text # Adapt if your API returns JSON, e.g., response.json()['choices'][0]['message']['content']
            
            print(f"--- Long-Term Plan from SecondMe ---\n{plan_text}\n---------------------------------")
            return plan_text
        except requests.exceptions.RequestException as e:
            return f"Error contacting SecondMe API: {e}"

    async def _arun(self, user_goal: str) -> str:
        raise NotImplementedError("Async not implemented.")
