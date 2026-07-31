"""
CSV Reader Module

Responsible for loading datasets safely.
"""

from pathlib import Path

import pandas as pd

from config import DEFAULT_ENCODING, SUPPORTED_FILE_TYPES
from logger import logger


def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Load a CSV dataset safely.

    Parameters
    ----------
    file_path : str
        Path to CSV file.

    Returns
    -------
    pd.DataFrame
        Loaded dataset.

    Raises
    ------
    FileNotFoundError
        If file does not exist.

    ValueError
        If file extension is unsupported.
    """

    path = Path(file_path)

    logger.info("Loading file: %s", path)

    if not path.exists():
        logger.error("File not found: %s", path)
        raise FileNotFoundError(f"{path} does not exist.")

    if path.suffix.lower() not in SUPPORTED_FILE_TYPES:
        logger.error("Unsupported file type: %s", path.suffix)
        raise ValueError(
            f"Supported file types: {SUPPORTED_FILE_TYPES}"
        )

    try:
        dataframe = pd.read_csv(
            path,
            encoding=DEFAULT_ENCODING,
        )

        logger.info(
            "Successfully loaded %d rows and %d columns",
            dataframe.shape[0],
            dataframe.shape[1],
        )

        return dataframe

    except pd.errors.EmptyDataError:
        logger.exception("CSV file is empty.")
        raise

    except pd.errors.ParserError:
        logger.exception("Unable to parse CSV.")
        raise

    except Exception:
        logger.exception("Unexpected error while loading CSV.")
        raise