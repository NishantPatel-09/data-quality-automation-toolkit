"""
Application entry point for the Data Quality Automation Toolkit.
"""

import argparse

from exceptions import (
    DatasetReadError,
    ExportError,
    InvalidFileTypeError,
    InvalidSchemaError,
    ValidationError,
)

from exporter import (
    export_clean_dataset,
    export_invalid_rows,
)

from logger import enable_verbose_logging, logger
from reader import load_dataset
from utils import generate_output_filename

from reporter import (
    display_console_report,
    generate_json_report,
    generate_text_report,
)

from validator import (
    clean_dataset,
    run_validations,
)


def parse_arguments():
    """
    Parse command-line arguments.
    """

    parser = argparse.ArgumentParser(
        description="Data Quality Automation Toolkit"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to input CSV file",
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable detailed logging",
    )

    return parser.parse_args()


def main():
    """
    Start the application.
    """

    logger.info(
        "Application started"
    )

    print("=" * 50)
    print(
        "Data Quality Automation Toolkit"
    )
    print("=" * 50)

    try:

        # --------------------------------------------------
        # Load Dataset
        # --------------------------------------------------

        args = parse_arguments()

        if args.verbose:
            enable_verbose_logging()
            logger.info("Verbose console logging enabled")

        dataframe = load_dataset(
            args.input
        )

        print(
            f"\nLoaded dataset: {args.input}"
        )

        print(
            f"Rows: {len(dataframe)}"
        )

        print(
            f"Columns: {len(dataframe.columns)}"
        )

        # --------------------------------------------------
        # Run Validations
        # --------------------------------------------------

        results, invalid_mask = (
            run_validations(dataframe)
        )

        # --------------------------------------------------
        # Generate Reports
        # --------------------------------------------------

        display_console_report(
            results
        )

        logger.info(
            "Console report displayed"
        )

        generate_text_report(
            results
        )

        logger.info(
            "Text report generated"
        )

        generate_json_report(
            results
        )

        logger.info(
            "JSON report created"
        )

        # --------------------------------------------------
        # Prepare Clean Dataset
        # --------------------------------------------------

        clean_dataframe = clean_dataset(
            dataframe,
            invalid_mask,
        )

        logger.info(
            "Clean dataset prepared: %d rows",
            len(clean_dataframe),
        )

        # --------------------------------------------------
        # Determine Source Delimiter
        # --------------------------------------------------

        source_delimiter = dataframe.attrs.get(
            "source_delimiter",
            ",",
        )

        logger.info(
            "Using source delimiter '%s' for exports",
            source_delimiter,
        )

        # --------------------------------------------------
        # Export Clean Dataset
        # --------------------------------------------------

        clean_filename = (
            generate_output_filename(
                "clean_sales"
            )
        )

        clean_output = (
            export_clean_dataset(
                dataframe,
                invalid_mask,
                clean_filename,
                delimiter=source_delimiter,
            )
        )

        # --------------------------------------------------
        # Export Invalid Rows
        # --------------------------------------------------

        invalid_filename = (
            generate_output_filename(
                "invalid_sales"
            )
        )

        invalid_output = (
            export_invalid_rows(
                dataframe,
                invalid_mask,
                invalid_filename,
                delimiter=source_delimiter,
            )
        )

        # --------------------------------------------------
        # Final Summary
        # --------------------------------------------------

        invalid_row_count = int(
            invalid_mask.sum()
        )

        clean_row_count = (
            len(dataframe)
            - invalid_row_count
        )

        print(
            "\n" + "=" * 50
        )

        print(
            "Processing Summary"
        )

        print(
            "=" * 50
        )

        print(
            f"Total rows      : "
            f"{len(dataframe)}"
        )

        print(
            f"Clean rows      : "
            f"{clean_row_count}"
        )

        print(
            f"Invalid rows    : "
            f"{invalid_row_count}"
        )

        print(
            f"Clean dataset   : "
            f"{clean_output}"
        )

        print(
            f"Invalid dataset : "
            f"{invalid_output}"
        )

    # --------------------------------------------------
    # Expected business exceptions
    # --------------------------------------------------

    except (
        InvalidSchemaError,
        InvalidFileTypeError,
        DatasetReadError,
        ValidationError,
        ExportError,
    ) as error:

        # These are expected input/application conditions,
        # so they should not be logged as unexpected errors
        # or with a traceback.
        logger.warning(
            "Application error: %s",
            error,
        )

        print(
            f"\nApplication Error: {error}"
        )

    # --------------------------------------------------
    # Unexpected exceptions
    # --------------------------------------------------

    except Exception as error:

        logger.exception(
            "Unexpected application error."
        )

        print(
            f"\nApplication Error: {error}"
        )

    finally:

        logger.info(
            "Application finished"
        )


if __name__ == "__main__":
    main()