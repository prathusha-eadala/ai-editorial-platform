from app.core.logger import configure_logging, get_logger


def test_get_logger() -> None:
    configure_logging()

    logger = get_logger(__name__)

    assert logger is not None


def test_logger_name() -> None:
    configure_logging()

    logger = get_logger("unit-test")

    assert logger is not None
