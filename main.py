"""
Application entry point.
"""

from logger import logger


def main():
    """
    Start the application.
    """

    logger.info("Application started")

    print("=" * 50)
    print("Data Quality Automation Toolkit")
    print("=" * 50)

    logger.info("Application finished")


if __name__ == "__main__":
    main()