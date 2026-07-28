"""
settings.py
===========

Application configuration.

This module defines the strongly typed configuration models for the
AI Editorial Platform.

Design
------
- Single BaseSettings entry point
- Nested configuration models
- Environment variable support
- Secret masking
- Runtime validation
"""

from __future__ import annotations

from pydantic import BaseModel, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class ApplicationSettings(BaseModel):
    """General application configuration."""

    name: str = "AI Editorial Platform"
    version: str = "0.1.0"
    environment: str = "development"
    debug: bool = False


class LoggingSettings(BaseModel):
    """Logging configuration."""

    level: str = "INFO"
    json_logs: bool = True


class HTTPSettings(BaseModel):
    """HTTP client configuration."""

    timeout: int = Field(
        default=30,
        ge=1,
        le=300,
        description="HTTP request timeout in seconds.",
    )

    max_retries: int = Field(
        default=3,
        ge=0,
        le=10,
        description="Maximum retry attempts.",
    )


class LLMSettings(BaseModel):
    """Large Language Model provider configuration."""

    openai_api_key: SecretStr | None = None
    anthropic_api_key: SecretStr | None = None
    google_api_key: SecretStr | None = None


class WordPressSettings(BaseModel):
    """WordPress publishing configuration."""

    url: str = ""
    username: str = ""
    password: SecretStr | None = None


class Settings(BaseSettings):
    """
    Root application configuration.

    Values are loaded from the environment or from the `.env` file.
    """

    app: ApplicationSettings = ApplicationSettings()

    logging: LoggingSettings = LoggingSettings()

    http: HTTPSettings = HTTPSettings()

    llm: LLMSettings = LLMSettings()

    wordpress: WordPressSettings = WordPressSettings()

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        env_nested_delimiter="__",
    )
