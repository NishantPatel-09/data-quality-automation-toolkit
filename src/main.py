"""
Application entry point.
"""

from reader import load_dataset
from logger import logger
from validator import run_validations
from reporter import ( 
    display_console_report, 
    generate_text_report, 
    generate_json_report 
)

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
            # Align the rule name to the left with a width of 20 characters and similarly for other columns.
            f"{result.rule:<20} | {result.status:<8} | {result.affected_rows:<5} | {result.details}"
        )


    """
    Report Generation
    """
    display_console_report(results)
    logger.info("Console repoert displayed")

    logger.info("Generating text reports")
    generate_text_report(results)

    generate_json_report(results)
    logger.info("JSON report created")


    logger.info("Application finished")


if __name__ == "__main__":
    main()