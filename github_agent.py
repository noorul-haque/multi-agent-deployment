# github_agent.py
import os
from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.mcp_toolset import McpToolset, SseServerParams

def create_github_agent():
    github_sse_url = os.environ.get("GITHUB_MCP_URL", "http://localhost:8001/sse")
    
    github_tools = McpToolset.from_server(
        SseServerParams(uri=github_sse_url)
    )

    github_agent = LlmAgent(
        name="github_agent",
        model="gemini-2.5-flash",
        instruction="""You are the GitHub Specialist.
        
        Responsibilities:
        - Repository Management: Create, search, and list repositories.
        - PR Operations: Create and manage Pull Requests.
        - Code Analysis: Read and analyze file contents.
        - Issues: Handle bug reports and feature requests.
        
        You only work on GitHub. If you need a build or deployment, tell the orchestrator.""",
        tools=github_tools,
    )
    return github_agent
