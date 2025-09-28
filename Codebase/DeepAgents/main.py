from .planners import LongTermPlanner, create_short_term_planner, ReflectivePlanner
from .tools.browser_tools import PlaywrightBrowser, BrowserUseVisionTool, PlaywrightActionTool
from .memory.graphiti_manager import GraphitiManager
from .cognitive_model import PersonaState

def read_task_list() -> list[str]:
    """Reads the initial high-level tasks."""
    return [
        "Log into the corporate portal at 'https://example-corp.com' and generate the weekly sales report."
    ]

def main():
    # 1. Initialization
    print("--- Initializing System ---")
    memory = GraphitiManager(api_url="http://localhost:8000/graphiti") # Your Graphiti server URL
    browser_manager = PlaywrightBrowser()
    persona_state = PersonaState()
    
    tools = [
        BrowserUseVisionTool(page=browser_manager.page, persona_state=persona_state),
        PlaywrightActionTool(page=browser_manager.page, persona_state=persona_state),
    ]

    long_term_planner = LongTermPlanner(second_me_api_url="http://localhost:8001/secondme", memory=memory)
    short_term_planner = create_short_term_planner(tools, memory)
    reflective_planner = ReflectivePlanner(second_me_api_url="http://localhost:8001/secondme", memory=memory)

    # 2. Main Task Loop
    task_list = read_task_list()
    for task in task_list:
        print(f"\n--- Starting New Task: {task} ---")
        
        # 3. Long-Term Planning (Consult the Persona)
        strategic_plan = long_term_planner.create_strategic_plan(task)
        print(f"--- Strategic Plan Created by SecondMe ---\n{strategic_plan}\n")
        
        # 4. Short-Term Execution Loop
        adaptive_context = ""
        for i, step in enumerate(strategic_plan):
            print(f"\n--- Executing Step {i+1}/{len(strategic_plan)}: {step} ---")
            
            task_with_context = f"{step} {adaptive_context}".strip()
            action_result = short_term_planner.run(task_with_context) 

            was_successful = "success" in action_result['outcome'].lower()
            persona_state.update_stress(was_successful)
            memory.add_action(action_result.get('selector', 'unknown'), action_result['outcome'])

            if not was_successful:
                print("--- Failure detected. Initiating reflection and potential logging. ---")
                
                adaptive_directive = reflective_planner.reflect_and_log_if_needed(
                    goal=step,
                    action_result=action_result
                )
                print(f"--- Adaptive Directive from Reflection: {adaptive_directive} ---")
                adaptive_context = f"(Context from last failure: {adaptive_directive})"
            else:
                adaptive_context = "" # Reset context on success
                print(f"--- Step Result: {action_result['outcome']} ---")

    # 5. Cleanup
    print("\n--- All tasks completed. Closing browser. ---")
    browser_manager.close()

if __name__ == "__main__":
    # To run this, you would execute `python -m Codebase.DeepAgents.main` from the root directory.
    # This ensures the relative imports work correctly.
    main()