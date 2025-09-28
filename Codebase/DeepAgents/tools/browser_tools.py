from langchain.tools import BaseTool
from playwright.sync_api import sync_playwright, Page, TimeoutError
import base64
import time
from ..cognitive_model import PersonaState
from PIL import Image
from io import BytesIO
import re

# This class manages a persistent browser instance
class PlaywrightBrowser:
    def __init__(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.page = self.browser.new_page()

    def close(self):
        self.browser.close()
        self.playwright.stop()

def analyze_screenshot_for_clutter(screenshot_data) -> dict:
    """
    Uses a multi-modal LLM to analyze a screenshot specifically for elements
    that cause cognitive load and clutter.
    
    Returns a dictionary with a \'clutter_score\' and a list of distractions.
    """
    
    # This is a highly specialized prompt for the multi-modal LLM (e.g., Gemini)
    clutter_analysis_prompt = '''
    Analyze the provided screenshot of a webpage. Your ONLY task is to identify and
    quantify visual clutter and distractions. Ignore the main content.
    
    Look for the following:
    - Pop-up modals (newsletter signups, special offers)
    - Banner ads (top, side, or in-content)
    - Auto-playing video players
    - Overlapping UI elements
    - Cookie consent banners that obscure the page
    - Multiple, competing calls-to-action

    Based on the density and intrusiveness of these elements, provide a JSON response with two keys:
    1. "distractions": A list of strings describing the clutter elements you found.
    2. "clutter_score": A float between 0.0 (a perfectly clean, focused UI) and 1.0 (an extremely cluttered, distracting UI).
    '''

    # --- MOCKED LLM CALL ---
    # In a real implementation, you would send the screenshot and the prompt
    # to your multi-modal model here.
    
    # Example 1: A clean page
    # mocked_response = {"distractions": [], "clutter_score": 0.1}
    
    # Example 2: A cluttered page
    mocked_response = {
        "distractions": ["Large pop-up modal for a newsletter", "Top banner advertisement", "Cookie consent banner at the bottom"],
        "clutter_score": 0.85
    }
    
    print(f"Clutter Analysis Complete: Score={mocked_response[\'clutter_score\']}, Found={mocked_response[\'distractions\']}")
    return mocked_response

class PlaywrightActionTool(BaseTool):
    name = "Website Interaction Controller"
    description = "Use this tool to perform actions on the website like clicking, typing, or navigating."
    page: Page
    persona_state: PersonaState

    def _get_element_info(self, command: str):
        """Parses a command to find the selector and get the element's bounding box."""
        # This is a simple parser. A more robust solution would be needed for complex commands.
        match = re.search(r"selector='([^']*)'|selector=\"([^\"]*)\"|\"([^\"]*)\"|'([^']*)'", command)
        if not match:
            return None, None
            
        selector = next(g for g in match.groups() if g is not None)
        element = self.page.query_selector(selector)
        if not element:
            return selector, None
            
        return selector, element.bounding_box()

    def _run(self, command: str, action_mode: str) -> dict:
        """
        Executes an action and returns a dictionary with the outcome and
        information about the element interacted with.
        """
        selector, bbox = self._get_element_info(command)
        full_screenshot_bytes = self.page.screenshot()
        
        outcome = ""
        try:
            if action_mode == 'careful':
                print("Executing in 'careful' mode...")
                if "fill" in command or "type" in command:
                    time.sleep(1.5) 
                else:
                    time.sleep(0.5)
                eval(f"self.page.{command}")
                outcome = f"Success: Successfully and carefully executed: {command}. New URL: {self.page.url}"
            
            elif action_mode == 'efficient':
                print("Executing in 'efficient' mode...")
                eval(f"self.page.{command}")
                outcome = f"Success: Efficiently executed: {command}."

            else: # 'normal' mode
                print("Executing in 'normal' mode...")
                eval(f"self.page.{command}")
                outcome = f"Success: Successfully executed: {command}."

        except TimeoutError as e:
            outcome = f"Failure: Failed to execute {command} in mode '{action_mode}'. Element not found in time. Error: {e}"
        except Exception as e:
            outcome = f"Failure: Failed to execute {command} in mode '{action_mode}'. Error: {e}"

        return {
            "outcome": outcome,
            "selector": selector,
            "bounding_box": bbox,
            "full_screenshot": full_screenshot_bytes,
            "page_url": self.page.url
        }

# You would import the browser-use library here
# import browser_use

class BrowserUseVisionTool(BaseTool):
    name = "Website Visual Scanner"
    description = "Use this to understand what is currently visible on the website."
    persona_state: PersonaState
    # browser_use_instance: browser_use.Browser

    # VISION RESTRAINT PARAMETERS EVOLVE HERE

    def _run(self, query: str, vision_prompt_addon: str) -> str:
        """
        Captures, analyzes for clutter, applies cognitive load, and then
        provides a state-aware description of the viewport.
        """
        
        # --- STEP 1: Capture the screen ---
        # annotated_image, text_summary = self.browser_use_instance.capture()
        # For mock, we assume we have the image data
        mock_screenshot_data = "path/to/screenshot.png"

        # --- STEP 2 (NEW): Analyze for clutter and apply cognitive load ---
        clutter_analysis = analyze_screenshot_for_clutter(mock_screenshot_data)
        self.persona_state.apply_cognitive_load_from_clutter(clutter_analysis[\'clutter_score\'])
        
        # Now, the agent\'s \'attention\' is already reduced before it even tries to solve the main task.
        print(f"Attention pool after clutter tax: {self.persona_state.resource_vector[\'attention\']:.2f}")

        # --- STEP 3: Proceed with the original vision task ---
        final_prompt = f"""
        Analyze the provided annotated screenshot of the webpage.
        
        Your primary query is: "{query}"
        
        Follow these state-based directives for your analysis:
        "{vision_prompt_addon}"
        
        The page has a clutter score of {clutter_analysis[\'clutter_score\']:.2f}. Be mindful of potential distractions.
        """
        
        # ... (rest of the vision tool logic as before) ...
        
        # Mocked result for demonstration
        result = "The page contains a login form with a \'Username\' input [13] and a \'Login\' button [12]. It is partially obscured by a pop-up ad."

        return result
