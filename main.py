# main.py
import os
import asyncio
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google.adk.agents.llm_agent import LlmAgent
from google.adk.runners import Runner

# Import our worker factories
from github_agent import create_github_agent
from jenkins_agent import create_jenkins_agent

app = FastAPI()

class Query(BaseModel):
    prompt: str

# 1. Worker Agents (Layer 4)
github_worker = create_github_agent()
jenkins_worker = create_jenkins_agent()

# 2. Orchestrator Agent (Layer 3 - A-to-A)
orchestrator_agent = LlmAgent(
    name="workflow_orchestrator",
    model="gemini-2.5-flash",
    instruction="""You are the Workflow Orchestrator. Your responsibility is to 
    execute technical plans by coordinating 'github_agent' and 'jenkins_agent'.
    
    Responsibilities:
    - Sequence the calls: e.g., get data from GitHub before passing it to Jenkins.
    - Pass variables: If GitHub creates a PR, ensure you pass that context to the Jenkins build.
    - Error Handling: If a worker fails, report the technical reason back to the Root Agent.""",
    sub_agents=[github_worker, jenkins_worker]
)

# 3. Root Agent (Layer 2 - User-Facing)
root_agent = LlmAgent(
    name="root_agent",
    model="gemini-2.5-pro",
    instruction="""You are the Root Entry Point for the Multi-Agent System.
    
    Responsibilities:
    - Understand User Intent: Interpret high-level human requests.
    - Task Structuring: Convert user prompts into clear, executable technical workflows.
    - Delegation: Hand over the structured plan to 'workflow_orchestrator' for execution.
    - Final Response: Present the results of the execution back to the user in a friendly way.""",
    sub_agents=[orchestrator_agent]
)

runner = Runner()

@app.get("/")
async def root():
    return {"message": "4-Tier Multi-Agent Orchestrator is running"}

@app.post("/execute")
async def execute_task(query: Query):
    try:
        response = await runner.run_async(agent=root_agent, prompt=query.prompt)
        return {"response": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
