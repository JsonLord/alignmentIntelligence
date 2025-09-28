from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI
from .memory.graphiti_manager import GraphitiManager
from .tools.mcpui_logger import MCPUI_Logger
from PIL import Image
from io import BytesIO
import requests

class LongTermPlanner:
    def __init__(self, second_me_api_url: str, memory: GraphitiManager):
        self.api_url = second_me_api_url
        self.memory = memory

    def create_strategic_plan(self, overall_goal: str) -> list[str]:
        """Consults the SecondMe persona to create a high-level plan."""
        prompt = f"""
        Reflecting on my core persona, create a high-level strategic plan 
        to achieve the following goal. Your output must be a simple, numbered 
        list of the main phases of the plan.

        Goal: "{overall_goal}"
        """
        # Call the SecondMe API (mocked for this example)
        # response = requests.post(self.api_url, json={"messages": [{"role": "user", "content": prompt}]})
        # plan_text = response.text
        
        # Mocked response
        plan_text = """
        1. Navigate to the website and analyze the login page.
        2. Enter the credentials and log in.
        3. Navigate to the dashboard and locate the 'Create Report' button.
        4. Generate the report and confirm its creation.
        """
        
        # Log the plan to the graph
        self.memory.add_thought("LongTermPlanner", plan_text)
        
        # Parse the plan into a list
        steps = [s.strip() for s in plan_text.strip().split('\n')]
        return [s.split('. ', 1)[1] for s in steps if s]

def create_short_term_planner(tools: list, memory: GraphitiManager):
    """Creates the LangChain agent for short-term coordination."""
    llm = ChatOpenAI(
        model="alias-fast",
        openai_api_key="your-helmholtz-key",
        openai_api_base="https://api.helmholtz-blablador.fz-juelich.de/v1"
    )

    system_prompt = f"""
    You are the Coordinator. Your job is to accomplish one specific task given to you.
    Do not try to complete the entire plan, only the current step.
    To do this, you have two types of tools: Vision and Action.
    1. First, ALWAYS use the 'Website Visual Scanner' to understand what is on the page.
    2. Then, based on what you see, decide on the single best action to take using the 'Website Interaction Controller'.
    3. After every action, use the vision tool again to confirm the result.
    
    Before making any decision, review the recent context.
    Current Context from Memory: {memory.get_contextual_summary()}
    """
    
    # Note: A more advanced agent type like Plan-and-Execute might be even better
    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True,
        agent_kwargs={'prefix': system_prompt},
        handle_parsing_errors=True
    )
    return agent

class ReflectivePlanner:
    def __init__(self, second_me_api_url: str, memory: GraphitiManager):
        self.api_url = second_me_api_url
        self.memory = memory
        self.mcpui_logger = MCPUI_Logger()

    def reflect_and_log_if_needed(self, goal: str, action_result: dict):
        """
        Performs reflection and, if the failure is deemed UI-related, logs
        the component to mcpui.dev.
        """
        # 1. Generate the reflection using the persona (same as before)
        # This prompt now gets all the rich context it needs.
        reflection_prompt = f"""
        Goal: {goal}
        Action Attempted: {action_result['selector']}
        Outcome: {action_result['outcome']}
        Analyze this failure from my persona's perspective...
        """
        # ... (call to SecondMe API to get the reflection_text) ...
        
        reflection_text = "This button was incredibly ambiguous. As a cautious user, its placement next to the 'Delete' button caused significant hesitation and stress, leading to this error." # Mocked reflection
        
        # 2. Judge if the UI is the culprit
        ui_keywords = ["confusing", "ambiguous", "unclear", "hidden", "obscured", "cluttered", "misleading"]
        if any(keyword in reflection_text.lower() for keyword in ui_keywords):
            
            # 3. If so, crop the image and log it
            if action_result["bounding_box"] and action_result["full_screenshot"]:
                bbox = action_result["bounding_box"]
                image = Image.open(BytesIO(action_result["full_screenshot"]))
                
                # Define cropping box (left, upper, right, lower)
                crop_box = (bbox['x'], bbox['y'], bbox['x'] + bbox['width'], bbox['y'] + bbox['height'])
                cropped_image = image.crop(crop_box)
                
                # Save to a byte array to send
                img_byte_arr = BytesIO()
                cropped_image.save(img_byte_arr, format='PNG')
                cropped_image_data = img_byte_arr.getvalue()
                
                self.mcpui_logger.log_difficult_component(
                    cropped_image_data=cropped_image_data,
                    goal=goal,
                    action=action_result['selector'],
                    outcome=action_result['outcome'],
                    reflection=reflection_text,
                    selector=action_result['selector'],
                    page_url=action_result['page_url']
                )

        # 4. Return the adaptive directive as usual
        # ... (parse adaptive conclusion from reflection_text) ...
        adaptive_directive = "The button is ambiguous. I will use the vision tool to re-identify my target before trying again."
        return adaptive_directive
