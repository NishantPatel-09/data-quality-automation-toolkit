from pathlib import Path

import pytest

from src.reader import load_dataset


def test_missing_file():

    with pytest.raises(FileNotFoundError):
        load_dataset("missing.csv")


def test_invalid_extension(tmp_path):

    file = tmp_path / "sample.txt"

    file.write_text("Hello")

    with pytest.raises(ValueError):
        load_dataset(str(file))