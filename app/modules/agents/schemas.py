from pydantic import BaseModel

class PromptRequest(BaseModel):
    prompt: str
    max_turns: int = 20

class AgentResponse(BaseModel):
    response: str