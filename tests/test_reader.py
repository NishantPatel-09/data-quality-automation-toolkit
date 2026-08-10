import pytest
import pandas as pd

from reader import load_dataset
from exceptions import (
    DatasetReadError,
    InvalidFileTypeError,
)



def test_load_valid_csv(tmp_path):
    csv = tmp_path / "sample.csv"

    pd.DataFrame(
        {
            "OrderID": [1001, 1002],
            "Customer": ["Alice", "Bob"],
            "Email": [
                "alice@example.com",
                "bob@example.com",
            ],
            "Sales": [100, 250],
        }
    ).to_csv(csv, index=False)

    df = load_dataset(csv)

    assert len(df) == 2
    assert str(df["OrderID"].dtype) == "Int64"


def test_empty_csv(tmp_path):
    csv = tmp_path / "empty.csv"

    csv.write_text("")

    with pytest.raises(DatasetReadError, match="CSV file is empty"):
        load_dataset(csv)


def test_missing_file():

    with pytest.raises(DatasetReadError, match="does not exist",):
        load_dataset("missing.csv")


def test_invalid_extension(tmp_path):

    file = tmp_path / "sample.txt"

    file.write_text("Hello")

    with pytest.raises(InvalidFileTypeError, match="Unsupported file type",):
        load_dataset(str(file))