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

# Instantiate the individual worker agents
github_worker = create_github_agent()
jenkins_worker = create_jenkins_agent()

# Build the Root Router Agent
root_agent = LlmAgent(
    name="operations_director",
    model="gemini-2.5-pro",
    instruction="""You are the Operations Director overseeing software pipelines.
    You do not execute technical tasks yourself. Instead, you analyze user requests 
    and delegate them to your team members:
    
    - Delegate code search, PR management, and branch tasks to 'github_agent'.
    - Delegate pipeline triggers, log inspection, and build jobs to 'jenkins_agent'.
    
    If a task requires both steps (e.g., 'Check code changes then trigger a build'), 
    orchestrate the execution sequentially by calling github_agent first, collecting 
    the output, and then passing it to jenkins_agent.""",
    sub_agents=[github_worker, jenkins_worker] 
)

runner = Runner()

@app.get("/")
async def root():
    return {"message": "Multi-Agent Orchestrator is running"}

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
