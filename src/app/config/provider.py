"""
provider.py
===========

Provides access to the application configuration.
"""

from __future__ import annotations

from functools import lru_cache

from app.config.settings import Settings


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the singleton Settings instance."""
    return Settings()


def reload_settings() -> Settings:
    """Reload the cached Settings instance."""
    get_settings.cache_clear()
    return get_settings()
