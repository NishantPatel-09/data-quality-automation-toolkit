import json

from pathlib import Path
from reporter import (
    generate_json_report,
    generate_text_report,
)
from validator import ValidationResult


def _results():
    return [ValidationResult("Missing Values","PASS",0,"No issues")]

def test_text_report(tmp_path,monkeypatch):
    from reporter import REPORT_DIR
    monkeypatch.setattr("reporter.REPORT_DIR",tmp_path)
    generate_text_report(_results())
    assert (tmp_path/"validation_report.txt").exists()

def test_json_report(tmp_path,monkeypatch):
    monkeypatch.setattr("reporter.REPORT_DIR",tmp_path)
    generate_json_report(_results())
    p=tmp_path/"validation_report.json"
    assert p.exists()
    assert json.loads(p.read_text())[0]["rule"]=="Missing Values"

def test_json_report_contains_complete_validation_result(tmp_path, monkeypatch):
    from reporter import generate_json_report

    monkeypatch.setattr("reporter.REPORT_DIR", tmp_path)

    results = [ValidationResult(
        "Email Validation",
        "FAIL",
        2,
        "2 rows contain invalid email addresses.",
    )]

    generate_json_report(results)

    report = json.loads(
        (tmp_path / "validation_report.json").read_text(encoding="utf-8")
    )

    assert report == [
        {
            "rule": "Email Validation",
            "status": "FAIL",
            "affected_rows": 2,
            "details": "2 rows contain invalid email addresses.",
        }
    ]
