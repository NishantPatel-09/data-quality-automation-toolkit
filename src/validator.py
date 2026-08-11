from dataclasses import dataclass
from typing import List, Optional, Tuple

import pandas as pd

from exceptions import ValidationError
from utils import is_valid_email


@dataclass
class ValidationResult:
    """
    Store the result of a single validation rule.
    """

    rule: str
    status: str
    affected_rows: int
    details: str


# --------------------------------------------------
# Internal validation helpers
# --------------------------------------------------


def _validate_dataframe(df: pd.DataFrame) -> None:
    """Validate that the supplied object is a pandas DataFrame."""

    if not isinstance(df, pd.DataFrame):
        raise ValidationError(
            "Validation requires a pandas DataFrame."
        )


# --------------------------------------------------
# Internal validation mask helpers
# --------------------------------------------------


def _get_missing_values_mask(df: pd.DataFrame) -> pd.Series:
    """
    Return a Boolean mask identifying rows that contain
    at least one missing value.
    """

    return df.isnull().any(axis=1)


def _get_duplicate_rows_mask(df: pd.DataFrame) -> pd.Series:
    """
    Return a Boolean mask identifying duplicate rows.

    The first occurrence is considered valid, while subsequent
    duplicate occurrences are marked as invalid.
    """

    return df.duplicated()


def _get_invalid_email_mask(
    df: pd.DataFrame,
    column: str = "Email",
) -> pd.Series:
    """
    Return a Boolean mask identifying rows with invalid email
    addresses.

    If the requested column does not exist, return a mask
    containing False for every row so that the validation does
    not independently classify the dataset as invalid.
    """

    column = column.strip()

    if column not in df.columns:
        return pd.Series(
            False,
            index=df.index,
            dtype=bool,
        )

    return ~df[column].map(is_valid_email)


def _get_negative_value_mask(
    df: pd.DataFrame,
    column: str = "Sales",
) -> pd.Series:
    """
    Return a Boolean mask identifying rows where the specified
    numeric column contains a negative value.

    Non-numeric values are treated as NaN and are therefore not
    classified as negative by this rule. Missing-value validation
    handles missing values separately.
    """

    column = column.strip()

    if column not in df.columns:
        return pd.Series(
            False,
            index=df.index,
            dtype=bool,
        )

    numeric_values = pd.to_numeric(
        df[column],
        errors="coerce",
    )

    return numeric_values.lt(0)


def _build_invalid_mask(df: pd.DataFrame) -> pd.Series:
    """
    Combine all row-level validation masks into a single mask.

    True  = row failed at least one validation rule.
    False = row did not fail any validation rule.
    """

    missing_mask = _get_missing_values_mask(df)

    duplicate_mask = _get_duplicate_rows_mask(df)

    invalid_email_mask = _get_invalid_email_mask(df)

    negative_value_mask = _get_negative_value_mask(df)

    return (
        missing_mask
        | duplicate_mask
        | invalid_email_mask
        | negative_value_mask
    )


# --------------------------------------------------
# Missing Values Validation Rule
# --------------------------------------------------


def check_missing_values(
    df: pd.DataFrame,
) -> ValidationResult:
    """
    Check the dataset for missing values.
    """

    _validate_dataframe(df)

    missing_mask = _get_missing_values_mask(df)

    missing_count = int(
        df.isnull().sum().sum()
    )

    affected_rows = int(
        missing_mask.sum()
    )

    if missing_count == 0:
        return ValidationResult(
            rule="Missing Values",
            status="PASS",
            affected_rows=0,
            details="No missing values found.",
        )

    return ValidationResult(
        rule="Missing Values",
        status="FAIL",
        affected_rows=affected_rows,
        details=(
            f"{affected_rows} rows contain "
            f"{missing_count} missing values."
        ),
    )


# --------------------------------------------------
# Duplicate Rows Validation Rule
# --------------------------------------------------


def check_duplicate_rows(
    df: pd.DataFrame,
) -> ValidationResult:
    """
    Check the dataset for duplicate rows.
    """

    _validate_dataframe(df)

    duplicate_mask = _get_duplicate_rows_mask(df)

    affected_rows = int(
        duplicate_mask.sum()
    )

    if affected_rows == 0:
        return ValidationResult(
            rule="Duplicate Rows",
            status="PASS",
            affected_rows=0,
            details="No duplicate rows found.",
        )

    return ValidationResult(
        rule="Duplicate Rows",
        status="FAIL",
        affected_rows=affected_rows,
        details=(
            f"{affected_rows} duplicate rows detected."
        ),
    )


# --------------------------------------------------
# Email Validation Rule
# --------------------------------------------------


def check_email_format(
    df: pd.DataFrame,
    column: str = "Email",
) -> ValidationResult:
    """
    Validate email addresses in the specified column.

    If the column does not exist, the rule is skipped.
    """

    _validate_dataframe(df)

    column = column.strip()

    if column not in df.columns:
        return ValidationResult(
            rule="Email Validation",
            status="PASS",
            affected_rows=0,
            details="Email column not found.",
        )

    invalid_email_mask = _get_invalid_email_mask(
        df,
        column,
    )

    affected_rows = int(
        invalid_email_mask.sum()
    )

    if affected_rows == 0:
        return ValidationResult(
            rule="Email Validation",
            status="PASS",
            affected_rows=0,
            details="All email addresses are valid.",
        )

    return ValidationResult(
        rule="Email Validation",
        status="FAIL",
        affected_rows=affected_rows,
        details=(
            f"{affected_rows} rows contain "
            f"invalid email addresses."
        ),
    )


# --------------------------------------------------
# Negative Values Validation Rule
# --------------------------------------------------


def check_negative_values(
    df: pd.DataFrame,
    column: str = "Sales",
) -> ValidationResult:
    """
    Check the specified numeric column for negative values.

    The column parameter is now actively used rather than
    checking every numeric column in the dataset.
    """

    _validate_dataframe(df)

    column = column.strip()

    if column not in df.columns:
        return ValidationResult(
            rule="Negative Values",
            status="PASS",
            affected_rows=0,
            details=(
                f"{column} column not found."
            ),
        )

    negative_value_mask = _get_negative_value_mask(
        df,
        column,
    )

    affected_rows = int(
        negative_value_mask.sum()
    )

    if affected_rows == 0:
        return ValidationResult(
            rule="Negative Values",
            status="PASS",
            affected_rows=0,
            details="No negative values.",
        )

    return ValidationResult(
        rule="Negative Values",
        status="FAIL",
        affected_rows=affected_rows,
        details=(
            f"{affected_rows} rows contain negative value."
        ),
    )


# --------------------------------------------------
# Run All Validations
# --------------------------------------------------


def run_validations(
    df: pd.DataFrame,
) -> Tuple[List[ValidationResult], pd.Series]:
    """
    Run all validation rules and return both validation
    results and a combined invalid-row mask.

    Returns:
        Tuple containing:

        1. List of ValidationResult objects.
        2. Boolean Pandas Series identifying invalid rows.
    """

    _validate_dataframe(df)

    results = []

    validation_rules = [
        check_missing_values,
        check_duplicate_rows,
        check_email_format,
        check_negative_values,
    ]

    for rule in validation_rules:
        results.append(rule(df))

    invalid_mask = _build_invalid_mask(df)

    return results, invalid_mask


# --------------------------------------------------
# Clean Dataset
# --------------------------------------------------


def clean_dataset(
    df: pd.DataFrame,
    invalid_mask: Optional[pd.Series] = None,
) -> pd.DataFrame:
    """
    Return a dataset containing only rows that passed
    all validation rules.

    If invalid_mask is provided, it is used directly.

    If invalid_mask is not provided, the function builds the
    mask using the same validation rules used by run_validations().
    """

    _validate_dataframe(df)

    if invalid_mask is None:
        invalid_mask = _build_invalid_mask(df)

    cleaned = df.loc[~invalid_mask].copy()

    return cleaned