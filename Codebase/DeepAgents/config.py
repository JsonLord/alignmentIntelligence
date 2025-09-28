import os

# --- Configuration for the Helmholtz API ---
# IMPORTANT: It's best practice to set this as an environment variable
# for security reasons.
# In your terminal: export HELMHOLTZ_API_KEY="your-api-key"
HELMHOLTZ_API_KEY = os.getenv("HELMHOLTZ_API_KEY")
HELMHOLTZ_API_BASE = "https://api.helmholtz-blablador.fz-juelich.de/v1"

# We'll use one of the powerful models for the executor.
# This Llama3 model seems like a great choice for general reasoning.
HELMHOLTZ_MODEL_NAME = "alias-large"
# For faster, simpler tasks, you could use: "alias-fast" or "1 - Ministral 8b - the fast model"
