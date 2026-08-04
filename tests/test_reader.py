import pytest
import pandas as pd

from pathlib import Path
from src.reader import load_dataset
from reader import load_dataset


def test_load_valid_csv(tmp_path):
    csv = tmp_path / "sample.csv"

    pd.DataFrame({"A": [1, 2]}).to_csv(csv, index=False)

    df = load_dataset(csv)

    assert len(df) == 2


def test_empty_csv(tmp_path):
    csv = tmp_path / "empty.csv"

    csv.write_text("")

    import pandas as pd
    import pytest

    with pytest.raises(pd.errors.EmptyDataError):
        load_dataset(csv)

def test_missing_file():

    with pytest.raises(FileNotFoundError):
        load_dataset("missing.csv")


def test_invalid_extension(tmp_path):

    file = tmp_path / "sample.txt"

    file.write_text("Hello")

    with pytest.raises(ValueError):
        load_dataset(str(file))