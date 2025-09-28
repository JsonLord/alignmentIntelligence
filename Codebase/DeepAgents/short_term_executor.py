from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI
from .config import HELMHOLTZ_MODEL_NAME, HELMHOLTZ_API_KEY, HELMHOLTZ_API_BASE
from .tools import short_term_tools

# STEP 3: CREATE THE SHORT-TERM EXECUTOR AGENT (MODIFIED)
# Here we instantiate the ChatOpenAI class but point it to the Helmholtz endpoint.
llm_executor = ChatOpenAI(
    model=HELMHOLTZ_MODEL_NAME,
    temperature=0,
    openai_api_key=HELMHOLTZ_API_KEY,
    openai_api_base=HELMHOLTZ_API_BASE,
    # It's good practice to set a client to handle retries, timeouts etc.
    # client=... 
)

# Initialize the agent that will use the Helmholtz LLM for its "thinking"
short_term_executor = initialize_agent(
    short_term_tools,
    llm_executor,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
    handle_parsing_errors=True # Important for robustness with different models
)
