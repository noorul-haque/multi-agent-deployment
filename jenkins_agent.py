# jenkins_agent.py
import os
from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.mcp_toolset import McpToolset, SseServerParams

def create_jenkins_agent():
    jenkins_sse_url = os.environ.get("JENKINS_MCP_URL", "http://localhost:8002/sse")

    jenkins_tools = McpToolset.from_server(
        SseServerParams(uri=jenkins_sse_url)
    )

    jenkins_agent = LlmAgent(
        name="jenkins_agent",
        model="gemini-2.5-flash",
        instruction="""You are a Build and Release Engineer. You operate strictly at 
        the pipeline and infrastructure execution layer using Jenkins. You have zero access 
        to edit source code or branches directly. Your job is executing and monitoring builds.""",
        tools=jenkins_tools,
    )
    return jenkins_agent
