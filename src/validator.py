from dataclasses import dataclass


@dataclass
class ValidationResult:
    rule: str
    status: str
    affected_rows: int
    details: str

"""
Missing Values Validation Rule
"""

import pandas as pd


def check_missing_values(df: pd.DataFrame) -> ValidationResult:
    missing = int(df.isna().sum().sum())

    if missing == 0:
        return ValidationResult(
            rule="Missing Values",
            status="PASS",
            affected_rows=0,
            details="No missing values found."
        )

    return ValidationResult(
        rule="Missing Values",
        status="FAIL",
        affected_rows=missing,
        details=f"{missing} missing values detected."
    )


"""
Duplicate Rows Validation Rule
"""

def check_duplicate_rows(df: pd.DataFrame) -> ValidationResult:

    duplicates = int(df.duplicated().sum())

    if duplicates == 0:

        return ValidationResult(
            rule="Duplicate Rows",
            status="PASS",
            affected_rows=0,
            details="No duplicate rows found."
        )

    return ValidationResult(
        rule="Duplicate Rows",
        status="FAIL",
        affected_rows=duplicates,
        details=f"{duplicates} duplicate rows detected."
    )


"""
Email Validation Rule
"""

import re

EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)


def check_email_format(
    df: pd.DataFrame,
    column: str = "Email"
) -> ValidationResult:

    if column.strip() not in df.columns:

        return ValidationResult(
            rule="Email Validation",
            status="PASS",
            affected_rows=0,
            details="Email column not found."
        )

    invalid = (~df[column].fillna("").str.match(EMAIL_PATTERN)).sum()

    if invalid == 0:

        return ValidationResult(
            rule="Email Validation",
            status="PASS",
            affected_rows=0,
            details="All email addresses are valid."
        )

    return ValidationResult(
        rule="Email Validation",
        status="FAIL",
        affected_rows=int(invalid),
        details=f"{invalid} invalid email(s)."
    )


"""
Negative Values Validation Rule
"""

def check_negative_values(
    df: pd.DataFrame,
    column: str = "Sales"
) -> ValidationResult:

    if column.strip() not in df.columns:

        return ValidationResult(
            rule="Negative Values",
            status="PASS",
            affected_rows=0,
            details="Sales column not found."
        )

    negatives = (df[column] < 0).sum()

    if negatives == 0:

        return ValidationResult(
            rule="Negative Values",
            status="PASS",
            affected_rows=0,
            details="No negative values."
        )

    return ValidationResult(
        rule="Negative Values",
        status="FAIL",
        affected_rows=int(negatives),
        details=f"{negatives} negative values detected."
    )


"""
Run All Validations
"""

def run_validations(df: pd.DataFrame):

    results = []

    validation_rules = [

        check_missing_values,

        check_duplicate_rows,

        check_email_format,

        check_negative_values,
    ]

    for rule in validation_rules:

        results.append(rule(df))

    return results


"""
Clean Dataset
"""

def clean_dataset(df):

    cleaned = df.copy()

    cleaned = cleaned.drop_duplicates()

    cleaned = cleaned.dropna()

    return cleaned