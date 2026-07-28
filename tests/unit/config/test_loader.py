from app.config.provider import get_settings


def test_settings_singleton() -> None:
    settings1 = get_settings()
    settings2 = get_settings()

    assert settings1 is settings2
