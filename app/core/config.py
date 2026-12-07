from functools import lru_cache
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,  # Immutable config in memory
    )

    APP_NAME: str = "OpsPulse-AI"
    ENVIRONMENT: str = Field(default="development", pattern="^(development|staging|production)$")
    WEBHOOK_SECRET: SecretStr = Field(..., description="Shared secret to verify webhook signatures")
    
    # LLM & Retrieval Config
    LLM_API_KEY: SecretStr = Field(..., description="API key for primary LLM provider")
    LLM_MODEL_NAME: str = "gemini-2.5-flash"
    LLM_TIMEOUT_SECONDS: int = Field(default=15, ge=5, le=60)
    VECTOR_DB_URL: str = Field(..., description="Connection URI for Vector Database")


@lru_cache
def get_settings() -> Settings:
    """Cached settings instance to avoid re-reading .env on every request."""
    return Settings()