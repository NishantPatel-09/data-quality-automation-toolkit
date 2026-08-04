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