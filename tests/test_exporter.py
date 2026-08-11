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

def test_export_clean_raises_export_error_on_write_failure(
    tmp_path,
    monkeypatch,
):
    from exceptions import ExportError

    df = pd.DataFrame(
        {
            "OrderID": [1001],
            "Sales": [100],
        }
    )

    invalid_mask = pd.Series(
        [False],
        index=df.index,
    )

    def fail_to_csv(*args, **kwargs):
        raise OSError("simulated write failure")

    monkeypatch.setattr(
        pd.DataFrame,
        "to_csv",
        fail_to_csv,
    )

    with pytest.raises(ExportError, match="Failed to export clean dataset"):
        export_clean_dataset(
            df,
            invalid_mask,
            "clean.csv",
            output_dir=tmp_path,
        )


def test_export_invalid_raises_export_error_on_write_failure(
    tmp_path,
    monkeypatch,
):
    from exceptions import ExportError

    df = pd.DataFrame(
        {
            "OrderID": [1001],
            "Sales": [-50],
        }
    )

    invalid_mask = pd.Series(
        [True],
        index=df.index,
    )

    def fail_to_csv(*args, **kwargs):
        raise OSError("simulated write failure")

    monkeypatch.setattr(
        pd.DataFrame,
        "to_csv",
        fail_to_csv,
    )

    with pytest.raises(ExportError, match="Failed to export invalid dataset"):
        export_invalid_rows(
            df,
            invalid_mask,
            output_dir=tmp_path,
        )


def test_export_preserves_source_delimiter(tmp_path):
    df = pd.DataFrame(
        {
            "OrderID": [1001, 1002],
            "Customer": ["Alice", "Bob"],
            "Email": ["alice@example.com", "bob@example.com"],
            "Sales": [100, 200],
        }
    )
    df.attrs["source_delimiter"] = "|"

    invalid_mask = pd.Series([False, True], index=df.index)

    output_path = export_clean_dataset(
        df,
        invalid_mask,
        "clean_pipe.csv",
        output_dir=tmp_path,
    )

    content = output_path.read_text(encoding="utf-8")
    assert "OrderID|Customer|Email|Sales" in content
    assert "1001|Alice|alice@example.com|100" in content


def test_export_clean_dataset_can_contain_zero_rows(tmp_path):
    df = pd.DataFrame(
        {
            "OrderID": [1001, 1002],
            "Sales": [100, -50],
        }
    )
    invalid_mask = pd.Series([True, True], index=df.index)

    output_path = export_clean_dataset(
        df,
        invalid_mask,
        "clean_empty.csv",
        output_dir=tmp_path,
    )

    exported = pd.read_csv(output_path)
    assert exported.empty
    assert list(exported.columns) == ["OrderID", "Sales"]
