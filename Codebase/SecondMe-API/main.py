import os
from Codebase.secondme_client import SecondMeClient
from Codebase.persona_manager import PersonaManager
from Codebase.training_manager import TrainingManager
from Codebase.integration_manager import IntegrationManager
from Codebase.roleplay_manager import RoleplayManager

# Configuration
BASE_URL = "https://harvesthealth-secondme-api.hf.space"  # Replace with your actual API base URL

def main():
    """
    Main function to run the SecondMe integration.
    """
    # Initialize the client and managers
    client = SecondMeClient(base_url=BASE_URL)
    persona_manager = PersonaManager(client)
    training_manager = TrainingManager(client)
    integration_manager = IntegrationManager(client)
    roleplay_manager = RoleplayManager(client)

    # 1. Check API Health
    print("1. Checking API Health...")
    health = client.check_health()
    if not health:
        print("API is not available. Exiting.")
        return
    print(f"API Health: {health}\n")

    # 2. Define Your Identity and Create a New Persona
    print("2. Creating a new persona...")
    new_persona_data = {
        "name": "Gemini Assistant",
        "description": "A helpful AI assistant integrated into an IDE, designed to be a proactive and efficient coding companion.",
        "email": "gemini.assistant@example.com"
    }
    persona_id = persona_manager.add_persona(new_persona_data)

    if not persona_id:
        print("Failed to create a new persona. Exiting.")
        return
    print(f"New persona created with ID: {persona_id}\n")

    # 3. Train the Persona with Advanced Configuration
    print("3. Starting training with advanced configuration...")
    training_response = training_manager.train_with_documents(
        persona_id,
        support_model="gpt-3.5-turbo", # Example model
        base_model="llama2-7b" # Example model
    )

    if not training_response:
        print("Training failed. Exiting.")
        return
    print(f"Training response: {training_response}\n")

    # 4. Interact with the Persona with Advanced Chat Settings
    print("4. Interacting with the persona with advanced settings...")
    query = "What are your core capabilities?"
    interaction_response = integration_manager.get_persona_interaction(
        persona_id,
        query,
        memory_retrieval=True,
        system_prompt="You are a helpful and concise assistant.",
        temperature=0.5
    )

    if not interaction_response:
        print("Interaction failed.")
    else:
        print(f"Query: {query}")
        print(f"Response: {interaction_response}\n")

    # 5. Create a Roleplay App
    print("5. Creating a Roleplay App...")
    roleplay_app_response = roleplay_manager.create_roleplay_app(
        persona_id,
        name="Nix Expert",
        description="A specialized persona that is an expert in Nix and Firebase Studio.",
        style="Formal and technical"
    )

    if not roleplay_app_response:
        print("Failed to create Roleplay App.")
    else:
        print(f"Roleplay App created: {roleplay_app_response}\n")

    # 6. List Roleplay Apps
    print("6. Listing Roleplay Apps...")
    roleplay_apps = roleplay_manager.get_roleplay_apps(persona_id)

    if not roleplay_apps:
        print("Failed to retrieve Roleplay Apps.")
    else:
        print("Available Roleplay Apps:")
        print(roleplay_apps)

if __name__ == "__main__":
    main()
