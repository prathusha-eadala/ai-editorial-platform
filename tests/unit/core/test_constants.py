from app.core.constants import (
    APP_NAME,
    APP_VERSION,
    DEFAULT_LOG_LEVEL,
)


def test_application_constants() -> None:
    assert APP_NAME == "AI Editorial Platform"
    assert APP_VERSION == "0.1.0"


def test_logging_constants() -> None:
    assert DEFAULT_LOG_LEVEL == "INFO"
