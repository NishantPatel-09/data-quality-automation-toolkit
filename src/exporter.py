"""
Dataset export utilities for the Data Quality Automation Toolkit.
"""

from pathlib import Path
from typing import Optional

import pandas as pd

from config import OUTPUT_DIR
from exceptions import ExportError
from logger import logger
from utils import generate_output_filename


def _validate_invalid_mask(
    dataframe: pd.DataFrame,
    invalid_mask: pd.Series,
) -> None:
    """
    Validate that the invalid-row mask is compatible
    with the supplied DataFrame.

    The mask must:

    - be a pandas Series
    - contain the same number of rows as the DataFrame
    - use the same index as the DataFrame
    """

    if not isinstance(
        invalid_mask,
        pd.Series,
    ):
        raise TypeError(
            "invalid_mask must be a pandas Series."
        )

    if len(invalid_mask) != len(dataframe):
        raise ValueError(
            "invalid_mask must contain exactly one "
            "value for each DataFrame row."
        )

    if not invalid_mask.index.equals(
        dataframe.index
    ):
        raise ValueError(
            "invalid_mask index must match "
            "the DataFrame index."
        )


def _get_output_delimiter(
    dataframe: pd.DataFrame,
    delimiter: Optional[str] = None,
) -> str:
    """
    Determine the delimiter to use for exported data.

    Priority:
    1. Explicitly supplied delimiter.
    2. Delimiter stored in DataFrame metadata.
    3. Comma fallback.
    """

    if delimiter is not None:
        return delimiter

    return dataframe.attrs.get(
        "source_delimiter",
        ",",
    )


def export_clean_dataset(
    dataframe: pd.DataFrame,
    invalid_mask: pd.Series,
    filename: str,
    output_dir: Optional[Path] = None,
    delimiter: Optional[str] = None,
) -> Path:
    """
    Export rows that passed all validation rules.

    Args:
        dataframe:
            Original dataset.

        invalid_mask:
            Boolean Series where True identifies
            an invalid row.

        filename:
            Name of the output CSV file.

        output_dir:
            Optional base output directory.
            Defaults to configured OUTPUT_DIR.

        delimiter:
            Optional delimiter for the output CSV.
            If omitted, the source delimiter is preserved.

    Returns:
        Path to the exported clean dataset.
    """

    _validate_invalid_mask(
        dataframe,
        invalid_mask,
    )

    base_output_dir = (
        Path(output_dir)
        if output_dir is not None
        else OUTPUT_DIR
    )

    try:
        clean_folder = (
            base_output_dir / "clean"
        )

        clean_folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        output_file = (
            clean_folder / filename
        )

        clean_dataframe = dataframe.loc[
            ~invalid_mask
        ].copy()

        output_delimiter = _get_output_delimiter(
            dataframe,
            delimiter,
        )

        clean_dataframe.to_csv(
            output_file,
            index=False,
            sep=output_delimiter,
        )
    except (OSError, ValueError, TypeError) as error:
        logger.error(
            "Failed to export clean dataset: %s",
            error,
        )
        raise ExportError(
            f"Failed to export clean dataset: {error}"
        ) from error

    logger.info(
        "Clean dataset exported: %s",
        output_file,
    )

    return output_file


def export_invalid_rows(
    dataframe: pd.DataFrame,
    invalid_mask: pd.Series,
    filename: Optional[str] = None,
    output_dir: Optional[Path] = None,
    delimiter: Optional[str] = None,
) -> Path:
    """
    Export rows that failed at least one validation rule.

    Args:
        dataframe:
            Original dataset.

        invalid_mask:
            Boolean Series where True identifies
            an invalid row.

        filename:
            Optional output filename.
            A timestamped filename is generated when
            not provided.

        output_dir:
            Optional base output directory.
            Defaults to configured OUTPUT_DIR.

        delimiter:
            Optional delimiter for the output CSV.
            If omitted, the source delimiter is preserved.

    Returns:
        Path to the exported invalid-row dataset.
    """

    _validate_invalid_mask(
        dataframe,
        invalid_mask,
    )

    base_output_dir = (
        Path(output_dir)
        if output_dir is not None
        else OUTPUT_DIR
    )

    try:
        invalid_folder = (
            base_output_dir / "invalid"
        )

        invalid_folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        if filename is None:
            filename = generate_output_filename(
                "invalid_rows"
            )

        output_file = (
            invalid_folder / filename
        )

        invalid_dataframe = dataframe.loc[
            invalid_mask
        ].copy()

        output_delimiter = _get_output_delimiter(
            dataframe,
            delimiter,
        )

        invalid_dataframe.to_csv(
            output_file,
            index=False,
            sep=output_delimiter,
        )
    except (OSError, ValueError, TypeError) as error:
        logger.error(
            "Failed to export invalid dataset: %s",
            error,
        )
        raise ExportError(
            f"Failed to export invalid dataset: {error}"
        ) from error

    logger.info(
        "Invalid rows exported: %s",
        output_file,
    )

    return output_file