from app.config.provider import reload_settings


def test_default_settings() -> None:
    settings = reload_settings()

    assert settings.app.name == "AI Editorial Platform"

    assert settings.logging.level == "INFO"

    assert settings.http.timeout == 30

    assert settings.http.max_retries == 3
