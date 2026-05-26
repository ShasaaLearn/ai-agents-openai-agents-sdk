from agents import Agent, Runner
from app.modules.agents.llm_model import model

agent = Agent(
    "assistant",
    instructions="You are a helpful assistant that answers questions and performs tasks for the user. Always be concise and to the point. If you don't know the answer, say you don't know.",
    model=model,
)

async def run_agent(user_input: str, max_turns: int = 20) -> str:
    runner = await Runner.run(agent, input=user_input, max_turns=max_turns)
    return runner.final_output
