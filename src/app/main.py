"""
Application entry point.
"""

from app.core.logger import configure_logging, get_logger

configure_logging()

logger = get_logger(__name__)


def main() -> None:
    """
    Start the application.
    """

    logger.info("AI Editorial Platform started.")


if __name__ == "__main__":
    main()
