from validator import ValidationResult

from pathlib import Path
from config import REPORT_DIR

import json
from dataclasses import asdict


def display_console_report(results: list[ValidationResult]) -> None:
    """
    Display validation results in the console.
    """

    print("\nValidation Summary")
    print("-" * 75)
    print(
        f"{'Rule':<25}"     # Align the rule name to the left with a width of 25 characters
        f"{'Status':<10}"   # Align the status to the left with a width of 10 characters
        f"{'Rows':<8}"      # Align the rows to the left with a width of 8 characters
        f"Details"           # Column header for details
    )
    print("-" * 75)

    for result in results:
        print(
            f"{result.rule:<25}"
            f"{result.status:<10}"
            f"{result.affected_rows:<8}"
            f"{result.details}"
        )

    print("-" * 75)



"""
Generate a text report of the validation results.
"""

def generate_text_report(results):

    REPORT_DIR.mkdir(exist_ok=True)

    report_path = REPORT_DIR / "validation_report.txt"

    with open(report_path, "w", encoding="utf-8") as report:

        report.write("DATA QUALITY VALIDATION REPORT\n")
        report.write("=" * 60)
        report.write("\n\n")

        for result in results:

            report.write(f"Rule: {result.rule}\n")
            report.write(f"Status: {result.status}\n")
            report.write(f"Affected Rows: {result.affected_rows}\n")
            report.write(f"Details: {result.details}\n")
            report.write("\n")



"""
Generate a JSON report of the validation results.
"""

def generate_json_report(results):

    REPORT_DIR.mkdir(exist_ok=True)

    report = [asdict(result) for result in results]

    with open(
        REPORT_DIR / "validation_report.json",
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
        )


def get_validation_summary(results):

    passed = sum(
        result.status == "PASS"
        for result in results
    )

    failed = sum(
        result.status == "FAIL"
        for result in results
    )

    return {
        "total_rules": len(results),
        "passed": passed,
        "failed": failed,
    }