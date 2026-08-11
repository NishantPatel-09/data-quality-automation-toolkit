from utils import (
    ensure_directory,
    generate_output_filename,
    generate_timestamp,
    is_valid_email,
)


def test_generate_timestamp():
    timestamp = generate_timestamp()

    assert len(timestamp) == 15


def test_output_filename():
    filename = generate_output_filename("clean")

    assert filename.startswith("clean_")


def test_valid_email():
    assert is_valid_email("user@example.com")


def test_invalid_email():
    assert not is_valid_email("invalid-email")


def test_directory_creation(tmp_path):
    folder = tmp_path / "reports"

    ensure_directory(folder)

    assert folder.exists()

def test_non_string_email_is_invalid():
    assert not is_valid_email(None)
    assert not is_valid_email(12345)
