"""
constants.py
============

Application-wide constants used throughout the AI Editorial Platform.

Purpose
-------
Provides a centralized location for application constants to avoid
magic strings and duplicated values across modules.

Guidelines
----------
- Do not store secrets here.
- Do not store configurable values here.
- Only immutable constants belong in this module.
"""

from __future__ import annotations

from typing import Final

# ---------------------------------------------------------------------
# Application
# ---------------------------------------------------------------------

APP_NAME: Final[str] = "AI Editorial Platform"
APP_VERSION: Final[str] = "0.1.0"

# ---------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------

DEFAULT_LOG_LEVEL: Final[str] = "INFO"

# ---------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------

DEFAULT_TIMEOUT_SECONDS: Final[int] = 30
DEFAULT_MAX_RETRIES: Final[int] = 3

# ---------------------------------------------------------------------
# Content
# ---------------------------------------------------------------------

DEFAULT_LANGUAGE: Final[str] = "en"

# ---------------------------------------------------------------------
# AI
# ---------------------------------------------------------------------

DEFAULT_TEMPERATURE: Final[float] = 0.2
DEFAULT_MAX_TOKENS: Final[int] = 4000

# ---------------------------------------------------------------------
# File Extensions
# ---------------------------------------------------------------------

YAML_EXTENSION: Final[str] = ".yaml"
JSON_EXTENSION: Final[str] = ".json"
MARKDOWN_EXTENSION: Final[str] = ".md"

# ---------------------------------------------------------------------
# Environment
# ---------------------------------------------------------------------

ENV_DEVELOPMENT: Final[str] = "development"
ENV_TEST: Final[str] = "test"
ENV_PRODUCTION: Final[str] = "production"
