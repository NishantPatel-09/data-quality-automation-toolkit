"""
Application entry point.
"""

from reader import load_dataset
from logger import logger


def main():
    """
    Start the application.
    """

    logger.info("Application started")

    print("=" * 50)
    print("Data Quality Automation Toolkit")
    print("=" * 50)


    try:

        dataframe = load_dataset(
            "data/sample/sales.csv"
        )

        print(dataframe.head())

    except Exception as error:
        print(f"Application Error: {error}")


    logger.info("Application finished")


if __name__ == "__main__":
    main()