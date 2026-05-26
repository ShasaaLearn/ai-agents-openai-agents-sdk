from agents.extensions.models.any_llm_model import AnyLLMModel
from app.core.settings import settings

model = AnyLLMModel(
    api_key=settings.openrouter_api_key,
    base_url=settings.openrouter_base_url,
    model=settings.model,
)