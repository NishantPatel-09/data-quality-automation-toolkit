"""Application logging configuration for the Data Quality Automation Toolkit."""

import logging

from config import LOG_DIR

LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "application.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


def enable_verbose_logging() -> None:
    """Enable verbose logging to the console for CLI execution."""

    logger.setLevel(logging.DEBUG)

    for handler in logger.handlers:
        if getattr(handler, "_verbose_console_handler", False):
            return

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    console_handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )
    )
    console_handler._verbose_console_handler = True
    logger.addHandler(console_handler)
