from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Application info
    app_name: str = "My FastAPI App"
    version: str = "0.1.0"
    
    # Provider LLMs
    openai_api_key: str | None = None
    openai_base_url: str = "https://api.openai.com/v1"
    openrouter_api_key: str
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    
    # Model
    model: str
    
    # Database
    db_url: str = "sqlite:///dev.db"
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    
settings = Settings() # type: ignore
    