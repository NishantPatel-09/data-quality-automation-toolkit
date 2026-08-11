"""Report generation and console presentation for validation results."""

import json
from dataclasses import asdict
from pathlib import Path

from config import REPORT_DIR
from validator import ValidationResult


def display_console_report(results: list[ValidationResult]) -> None:
    """Display validation results in the console."""

    print("\nValidation Summary")
    print("-" * 75)
    print(
        f"{'Rule':<25}"
        f"{'Status':<10}"
        f"{'Rows':<8}"
        "Details"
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


def generate_text_report(results: list[ValidationResult]) -> Path:
    """Generate and save a text validation report."""

    REPORT_DIR.mkdir(exist_ok=True)
    report_path = REPORT_DIR / "validation_report.txt"

    with report_path.open("w", encoding="utf-8") as report:
        report.write("DATA QUALITY VALIDATION REPORT\n")
        report.write("=" * 60)
        report.write("\n\n")

        for result in results:
            report.write(f"Rule: {result.rule}\n")
            report.write(f"Status: {result.status}\n")
            report.write(f"Affected Rows: {result.affected_rows}\n")
            report.write(f"Details: {result.details}\n")
            report.write("\n")

    return report_path


def generate_json_report(results: list[ValidationResult]) -> Path:
    """Generate and save a JSON validation report."""

    REPORT_DIR.mkdir(exist_ok=True)
    report_path = REPORT_DIR / "validation_report.json"
    report = [asdict(result) for result in results]

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return report_path


def get_validation_summary(results: list[ValidationResult]) -> dict[str, int]:
    """Return counts of total, passed, and failed validation rules."""

    passed = sum(result.status == "PASS" for result in results)
    failed = sum(result.status == "FAIL" for result in results)

    return {
        "total_rules": len(results),
        "passed": passed,
        "failed": failed,
    }
