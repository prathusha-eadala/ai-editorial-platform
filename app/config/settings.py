from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Global application configuration.

    Values are loaded from the environment or a .env file.
    """

    app_name: str = Field(default="AI Editorial Platform")
    app_env: str = Field(default="development")
    log_level: str = Field(default="INFO")

    openai_api_key: str = Field(default="")
    anthropic_api_key: str = Field(default="")
    google_api_key: str = Field(default="")

    wordpress_url: str = Field(default="")
    wordpress_username: str = Field(default="")
    wordpress_password: str = Field(default="")

    http_timeout: int = Field(default=30, ge=1)
    max_retries: int = Field(default=3, ge=1)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()
