"""
Application entry point.
"""

from reader import load_dataset
from logger import logger
from validator import run_validations

def main():
    """
    Start the application.
    """

    logger.info("Application started")

    print("=" * 50)
    print("Data Quality Automation Toolkit")
    print("=" * 50)


    """
    Load the dataset.
    """

    try:
        dataframe = load_dataset(
            "data/sample/sales.csv"
        )

        print(dataframe.head())

    except Exception as error:
        print(f"Application Error: {error}")


    """
    Run Validations
    """

    results = run_validations(dataframe)

    for result in results:
        print(
            f"{result.rule:<20} | {result.status:<8} | {result.affected_rows:<5} | {result.details}"
        )


    logger.info("Application finished")


if __name__ == "__main__":
    main()