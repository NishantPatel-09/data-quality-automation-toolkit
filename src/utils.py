from datetime import datetime
from pathlib import Path
import re

EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)


def generate_timestamp() -> str:
    """Return current timestamp in YYYYMMDD_HHMMSS format."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def generate_output_filename(prefix: str, extension: str = ".csv") -> str:
    """Generate a timestamped output filename."""
    return f"{prefix}_{generate_timestamp()}{extension}"


def is_valid_email(email: str) -> bool:
    """Validate an email address."""
    if not isinstance(email, str):
        return False
    return bool(EMAIL_PATTERN.fullmatch(email.strip()))


def ensure_directory(path: Path) -> None:
    """Create a directory if it does not already exist."""
    path.mkdir(parents=True, exist_ok=True)