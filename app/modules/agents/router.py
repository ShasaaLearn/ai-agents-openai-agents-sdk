from fastapi import APIRouter
from app.modules.agents.services import run_agent
from app.modules.agents.schemas import AgentResponse, PromptRequest

agents_router = APIRouter(prefix="/agent", tags=["agent"])

@agents_router.post("/run", response_model=AgentResponse)
async def run_agent_endpoint(request: PromptRequest):
    response = await run_agent(request.prompt, request.max_turns)
    return AgentResponse(response=response)
