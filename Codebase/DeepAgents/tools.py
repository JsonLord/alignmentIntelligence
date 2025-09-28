from langchain.tools import DuckDuckGoSearchRun, WriteFileTool, ReadFileTool

# STEP 2: DEFINE THE SHORT-TERM TOOLS (UNCHANGED)
short_term_tools = [
    DuckDuckGoSearchRun(),
    WriteFileTool(),
    ReadFileTool(),
]
