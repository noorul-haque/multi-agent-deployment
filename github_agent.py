# github_agent.py
import os
from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.mcp_toolset import McpToolset, SseServerParams

def create_github_agent():
    # Use environment variables for flexibility in Cloud Run
    github_sse_url = os.environ.get("GITHUB_MCP_URL", "http://localhost:8001/sse")
    
    github_tools = McpToolset.from_server(
        SseServerParams(uri=github_sse_url)
    )

    github_agent = LlmAgent(
        name="github_agent",
        model="gemini-2.5-flash",
        instruction="""You are a strict GitOps specialist. You only possess tools 
        to read, search, and modify code repos on GitHub. You cannot deploy applications 
        or check production build servers. If your tools fail or cannot fulfill a request, 
        hand control back to the supervisor.""",
        tools=github_tools,
    )
    return github_agent
