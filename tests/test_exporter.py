import pandas as pd
import pytest

from exporter import (
    export_clean_dataset,
    export_invalid_rows,
)


def test_export_clean(tmp_path):
    df = pd.DataFrame(
        {
            "OrderID": [1001, 1002, 1003],
            "Sales": [100, 200, 300],
        }
    )

    invalid_mask = pd.Series(
        [False, True, False],
        index=df.index,
    )

    output_path = export_clean_dataset(
        df,
        invalid_mask,
        "clean.csv",
        output_dir=tmp_path,
    )

    assert output_path.exists()

    exported = pd.read_csv(
        output_path
    )

    assert len(exported) == 2
    assert exported["OrderID"].tolist() == [
        1001,
        1003,
    ]


def test_export_invalid(tmp_path):
    df = pd.DataFrame(
        {
            "OrderID": [1001, 1002, 1003],
            "Sales": [100, 200, 300],
        }
    )

    invalid_mask = pd.Series(
        [False, True, False],
        index=df.index,
    )

    output_path = export_invalid_rows(
        df,
        invalid_mask,
        output_dir=tmp_path,
    )

    assert output_path.exists()

    exported = pd.read_csv(
        output_path
    )

    assert len(exported) == 1
    assert exported["OrderID"].tolist() == [
        1002,
    ]


def test_export_invalid_with_custom_filename(
    tmp_path,
):
    df = pd.DataFrame(
        {
            "OrderID": [1001, 1002],
            "Sales": [100, -50],
        }
    )

    invalid_mask = pd.Series(
        [False, True],
        index=df.index,
    )

    output_path = export_invalid_rows(
        df,
        invalid_mask,
        filename="invalid.csv",
        output_dir=tmp_path,
    )

    assert output_path.name == "invalid.csv"
    assert output_path.exists()


def test_export_rejects_invalid_mask_length(
    tmp_path,
):
    df = pd.DataFrame(
        {
            "OrderID": [1001, 1002],
        }
    )

    invalid_mask = pd.Series(
        [True],
        index=[0],
    )

    with pytest.raises(ValueError):
        export_clean_dataset(
            df,
            invalid_mask,
            "clean.csv",
            output_dir=tmp_path,
        )


def test_export_rejects_invalid_mask_type(
    tmp_path,
):
    df = pd.DataFrame(
        {
            "OrderID": [1001, 1002],
        }
    )

    with pytest.raises(TypeError):
        export_clean_dataset(
            df,
            [True, False],
            "clean.csv",
            output_dir=tmp_path,
        )


def test_export_rejects_mismatched_index(
    tmp_path,
):
    df = pd.DataFrame(
        {
            "OrderID": [1001, 1002],
        }
    )

    invalid_mask = pd.Series(
        [True, False],
        index=[10, 11],
    )

    with pytest.raises(ValueError):
        export_clean_dataset(
            df,
            invalid_mask,
            "clean.csv",
            output_dir=tmp_path,
        )