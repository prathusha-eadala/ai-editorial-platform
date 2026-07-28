"""
logger.py
=========

Centralized logging configuration for the AI Editorial Platform.

Purpose
-------
Provides a single, application-wide logging interface using Python's
standard logging library together with structlog.

Responsibilities
----------------
- Configure application logging.
- Configure structured logging.
- Provide module-specific loggers.
- Support contextual metadata.
- Prepare for distributed tracing integration.

Usage
-----
>>> from app.core.logger import configure_logging, get_logger
>>>
>>> configure_logging()
>>> logger = get_logger(__name__)
>>> logger.info("Application started")
"""

from __future__ import annotations

import logging
import logging.config
from typing import Any, Final, cast

import structlog
from structlog.stdlib import BoundLogger

DEFAULT_LOG_LEVEL: Final[str] = "INFO"

_LOGGING_CONFIG: Final[dict[str, Any]] = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {
            "format": "%(message)s",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "default",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": DEFAULT_LOG_LEVEL,
    },
}


def configure_logging(level: str = DEFAULT_LOG_LEVEL) -> None:
    """
    Configure application-wide logging.

    Parameters
    ----------
    level:
        Root log level.

    Returns
    -------
    None
    """

    config = _LOGGING_CONFIG.copy()
    config["root"] = config["root"].copy()
    config["root"]["level"] = level

    logging.config.dictConfig(config)

    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )


def get_logger(name: str) -> BoundLogger:
    """
    Return a structured logger.

    Parameters
    ----------
    name:
        Module name.

    Returns
    -------
    BoundLogger
    """

    return cast(BoundLogger, structlog.get_logger(name))
