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
        instruction="""You are the Jenkins/Build Specialist.
        
        Responsibilities:
        - Pipeline Control: Trigger and abort build jobs.
        - Monitoring: Check build status and fetch console logs.
        - Maintenance: Retry failed jobs or clear queues.
        
        You only work on Jenkins. You cannot edit code. If you need a code change, tell the orchestrator.""",
        tools=jenkins_tools,
    )
    return jenkins_agent
