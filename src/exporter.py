from datetime import datetime


def generate_output_filename(prefix: str, extension: str = ".csv") -> str:
    """
    Generate a timestamped filename.

    Example:
    clean_sales_20260731_114530.csv
    """

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    return f"{prefix}_{timestamp}{extension}"


"""
Export clean dataset to CSV file.
"""

from pathlib import Path

import pandas as pd

from config import OUTPUT_DIR
from logger import logger


def export_clean_dataset(
    dataframe: pd.DataFrame,
    filename: str,
) -> Path:

    clean_folder = OUTPUT_DIR / "clean"

    clean_folder.mkdir(parents=True, exist_ok=True)

    output_file = clean_folder / filename

    dataframe.to_csv(
        output_file,
        index=False,
    )

    logger.info(
        "Clean dataset exported: %s",
        output_file,
    )

    return output_file


"""
Export bad dataset to CSV file.
"""

def get_invalid_rows(df):

    invalid = df[

        df.isna().any(axis=1)

        | df.duplicated()

    ]

    return invalid


def export_invalid_rows(df):

    invalid_folder = OUTPUT_DIR / "invalid"

    invalid_folder.mkdir(
        parents=True,
        exist_ok=True,
    )

    filename = generate_output_filename(
        "invalid_rows"
    )

    path = invalid_folder / filename

    df.to_csv(path, index=False)

    logger.info(
        "Invalid rows exported: %s", path,
    )

    return path
