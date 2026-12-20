from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="../.env",
        env_ignore_empty=True,
        extra="ignore",
    )
    API_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Local AI Agents API"

    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_BASE_MODEL: str = "gemma3"
    MEDICAL_IMAGING_MODEL: str = "gemma3"


settings = Settings()  # type: ignore
