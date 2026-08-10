import sys
from pathlib import Path

import pandas as pd
import pytest


# Add the project's src directory to Python's import path.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"

sys.path.insert(0, str(SRC_DIR))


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
            "OrderID": [1001, 1001, 1003],
            "Customer": [
                "Alice",
                "Alice",
                None,
            ],
            "Email": [
                "alice@example.com",
                "alice@example.com",
                "invalid-email",
            ],
            "Sales": [100, 100, -50],
        }
    )