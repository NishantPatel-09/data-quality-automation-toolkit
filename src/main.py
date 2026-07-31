"""
Application entry point.
"""

from exporter import export_clean_dataset, export_invalid_rows, generate_output_filename, get_invalid_rows

from reader import load_dataset
from logger import logger
from validator import clean_dataset, run_validations
from reporter import ( 
    display_console_report, 
    generate_text_report, 
    generate_json_report 
)

"""
Argparse for command-line arguments.
"""

import argparse


def parse_arguments():

    parser = argparse.ArgumentParser(
        description="Data Quality Automation Toolkit"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to input CSV file"
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable detailed logging"
    )

    return parser.parse_args()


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
        # dataframe = load_dataset(
        #     "data/sample/sales.csv"
        # )

        args = parse_arguments()

        dataframe = load_dataset(args.input)

        print(dataframe.head())


        """
        Run Validations
        """

        results = run_validations(dataframe)

        # for result in results:
        #     print(
        #         # Align the rule name to the left with a width of 20 characters and similarly for other columns.
        #         f"{result.rule:<20} | {result.status:<8} | {result.affected_rows:<5} | {result.details}"
        #     )


        """
        Report Generation
        """
        display_console_report(results)
        logger.info("Console report displayed")

        logger.info("Generating text reports")
        generate_text_report(results)

        generate_json_report(results)
        logger.info("JSON report created")




        clean_dataframe = clean_dataset(dataframe)

        export_clean_dataset( clean_dataframe,
        generate_output_filename("clean_sales"),
        )

        invalid_rows = get_invalid_rows(dataframe)

        export_invalid_rows(invalid_rows)


    except Exception as error:
        print(f"Application Error: {error}")    



    logger.info("Application finished")

if __name__ == "__main__":
    main()