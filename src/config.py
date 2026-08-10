"""
Application configuration settings.
"""

from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Project folders
DATA_DIR = BASE_DIR / "data"
INPUT_DIR = DATA_DIR / "input"
OUTPUT_DIR = DATA_DIR / "output"

REPORT_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "logs"

# Supported files
SUPPORTED_FILE_TYPES = [".csv"]

# Default encoding
DEFAULT_ENCODING = "utf-8"


# ==========================================
# CSV Reader Configuration
# ==========================================

REQUIRED_COLUMNS = [
    "OrderID",
    "Customer",
    "Email",
    "Sales",
]

SUPPORTED_DELIMITERS = [
    ",",
    ";",
    "|",
    "\t",
]