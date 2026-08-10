"""
CSV Reader Module

Responsible for loading datasets safely.
"""

from pathlib import Path
from typing import Optional
import csv

import pandas as pd

from config import (
    DEFAULT_ENCODING,
    SUPPORTED_DELIMITERS,
    SUPPORTED_FILE_TYPES,
    REQUIRED_COLUMNS,
)
from logger import logger
from exceptions import (
    InvalidSchemaError,
    InvalidFileTypeError,
    DatasetReadError,
)


def normalize_column_types(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Normalize common column data types while preserving
    missing values.
    """

    if "OrderID" in df.columns:
        df["OrderID"] = pd.to_numeric(
            df["OrderID"],
            errors="coerce",
        ).astype("Int64")

    if "Sales" in df.columns:
        df["Sales"] = pd.to_numeric(
            df["Sales"],
            errors="coerce",
        )

    if "Customer" in df.columns:
        df["Customer"] = df["Customer"].astype("string")

    if "Email" in df.columns:
        df["Email"] = df["Email"].astype("string")

    return df


def detect_delimiter(
    file_path: Path,
) -> str:
    """
    Automatically detect the delimiter used
    in a CSV file.
    """

    with open(
        file_path,
        "r",
        encoding=DEFAULT_ENCODING,
        newline="",
    ) as csv_file:

        sample = csv_file.read(2048)

    # An empty or whitespace-only file does not contain
    # enough information for delimiter detection.
    if not sample.strip():
        raise DatasetReadError(
            "CSV file is empty."
        )

    try:
        dialect = csv.Sniffer().sniff(
            sample,
            delimiters=SUPPORTED_DELIMITERS,
        )

        logger.info(
            "Detected delimiter: '%s'",
            dialect.delimiter,
        )

        return dialect.delimiter

    except csv.Error:
        logger.warning(
            "Unable to detect delimiter. Using comma."
        )

        return ","


def validate_schema(
    df: pd.DataFrame,
) -> None:
    """
    Validate that all required columns exist.
    """

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise InvalidSchemaError(
            "Missing required column(s): "
            + ", ".join(missing_columns)
        )

    logger.info(
        "Schema validation passed."
    )


def load_dataset(
    file_path: str,
    delimiter: Optional[str] = None,
) -> pd.DataFrame:
    """
    Load a CSV dataset safely.

    Parameters
    ----------
    file_path : str
        Path to CSV file.

    delimiter : Optional[str]
        Delimiter to use when reading the file.
        If None, the delimiter is detected automatically.

    Returns
    -------
    pd.DataFrame
        Loaded and normalized dataset.

    Raises
    ------
    InvalidFileTypeError
        If the file extension is unsupported.

    InvalidSchemaError
        If required columns are missing.

    DatasetReadError
        If the dataset cannot be read.
    """

    path = Path(file_path)

    logger.info(
        "Loading file: %s",
        path,
    )

    if not path.exists():
        raise DatasetReadError(
            f"{path} does not exist."
        )

    if path.suffix.lower() not in SUPPORTED_FILE_TYPES:
        raise InvalidFileTypeError(
            f"Unsupported file type: {path.suffix}. "
            f"Supported file types: "
            f"{SUPPORTED_FILE_TYPES}"
        )

    try:

        if delimiter is None:
            delimiter = detect_delimiter(path)

        dataframe = pd.read_csv(
            path,
            encoding=DEFAULT_ENCODING,
            sep=delimiter,
        )

        validate_schema(dataframe)

        dataframe = normalize_column_types(
            dataframe
        )

        # Preserve the delimiter used by the source
        # dataset so downstream exporters can reuse it.
        dataframe.attrs[
            "source_delimiter"
        ] = delimiter

        logger.info(
            "Normalized column types."
        )

        logger.info(
            "Successfully loaded %d rows and %d columns",
            dataframe.shape[0],
            dataframe.shape[1],
        )

        return dataframe

    except (
        InvalidSchemaError,
        DatasetReadError,
    ):
        raise

    except pd.errors.EmptyDataError as error:
        raise DatasetReadError(
            "CSV file is empty."
        ) from error

    except pd.errors.ParserError as error:
        raise DatasetReadError(
            "Unable to parse CSV file."
        ) from error

    except Exception as error:
        logger.exception(
            "Unexpected error while loading CSV."
        )

        raise DatasetReadError(
            f"Unable to read dataset: {error}"
        ) from error