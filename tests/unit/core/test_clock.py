from datetime import UTC

from app.core.clock import Clock


def test_utc_now() -> None:
    now = Clock.utcnow()

    assert now.tzinfo == UTC


def test_iso_timestamp() -> None:
    timestamp = Clock.iso_timestamp()

    assert "T" in timestamp


def test_unix_timestamp() -> None:
    timestamp = Clock.unix_timestamp()

    assert timestamp > 0
