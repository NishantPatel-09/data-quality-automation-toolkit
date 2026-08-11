from validator import (
    check_duplicate_rows,
    check_email_format,
    check_missing_values,
    check_negative_values,
    clean_dataset,
    run_validations,
)


def test_missing_values_pass(sample_dataframe):
    result = check_missing_values(sample_dataframe)

    assert result.status == "PASS"
    assert result.affected_rows == 0


def test_missing_values_fail(invalid_dataframe):
    result = check_missing_values(invalid_dataframe)

    assert result.status == "FAIL"
    assert result.affected_rows > 0


def test_duplicate_rows_detected(invalid_dataframe):
    result = check_duplicate_rows(invalid_dataframe)

    assert result.status == "FAIL"


def test_duplicate_rows_pass(sample_dataframe):
    result = check_duplicate_rows(sample_dataframe)

    assert result.status == "PASS"


def test_email_validation_pass(sample_dataframe):
    result = check_email_format(sample_dataframe)

    assert result.status == "PASS"


def test_email_validation_fail(invalid_dataframe):
    result = check_email_format(invalid_dataframe)

    assert result.status == "FAIL"


def test_negative_values_pass(sample_dataframe):
    result = check_negative_values(sample_dataframe)

    assert result.status == "PASS"


def test_negative_values_fail(invalid_dataframe):
    result = check_negative_values(invalid_dataframe)

    assert result.status == "FAIL"


def test_run_validations_returns_all_rules(sample_dataframe):
    results, invalid_mask = run_validations(
        sample_dataframe
    )

    assert len(results) == 4
    assert len(invalid_mask) == len(
        sample_dataframe
    )
    assert invalid_mask.dtype == bool


def test_run_validations_identifies_invalid_rows(invalid_dataframe,):
    results, invalid_mask = run_validations(
        invalid_dataframe
    )

    assert len(results) == 4
    assert invalid_mask.tolist() == [
        False,
        True,
        True,
    ]


def test_clean_dataset_removes_bad_records(invalid_dataframe):
    cleaned = clean_dataset(invalid_dataframe)

    assert len(cleaned) < len(invalid_dataframe)

def test_run_validations_rejects_non_dataframe():
    import pytest

    from exceptions import ValidationError

    with pytest.raises(
        ValidationError,
        match="requires a pandas DataFrame",
    ):
        run_validations([1, 2, 3])


def test_clean_dataset_rejects_non_dataframe():
    import pytest

    from exceptions import ValidationError

    with pytest.raises(
        ValidationError,
        match="requires a pandas DataFrame",
    ):
        clean_dataset([1, 2, 3])


def test_email_validation_supports_custom_column():
    import pandas as pd

    df = pd.DataFrame({
        "ContactEmail": ["valid@example.com", "invalid-email"],
    })

    result = check_email_format(df, column="ContactEmail")

    assert result.status == "FAIL"
    assert result.affected_rows == 1


def test_negative_validation_supports_custom_column():
    import pandas as pd

    df = pd.DataFrame({
        "Amount": [100, -25, 50],
    })

    result = check_negative_values(df, column="Amount")

    assert result.status == "FAIL"
    assert result.affected_rows == 1
