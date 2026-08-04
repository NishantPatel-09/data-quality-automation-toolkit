import pandas as pd
import pytest


@pytest.fixture
def sample_dataframe():
    """Valid sample dataset."""
    return pd.DataFrame(
        {
            "Name": ["Alice", "Bob", "Charlie"],
            "Email": [
                "alice@example.com",
                "bob@example.com",
                "charlie@example.com",
            ],
            "Sales": [100, 250, 300],
        }
    )


@pytest.fixture
def invalid_dataframe():
    """Dataset containing common data quality issues."""
    return pd.DataFrame(
        {
            "Name": ["Alice", "Alice", None],
            "Email": [
                "alice@example.com",
                "invalid-email",
                "",
            ],
            "Sales": [100, 100, -50],
        }
    )