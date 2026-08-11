class DataQualityToolkitError(Exception):
    """Base exception for the application."""


class InvalidFileTypeError(DataQualityToolkitError):
    """Raised when an unsupported file type is provided."""


class DatasetReadError(DataQualityToolkitError):
    """Raised when a dataset cannot be read."""


class ValidationError(DataQualityToolkitError):
    """Raised when validation cannot be completed."""


class ExportError(DataQualityToolkitError):
    """Raised when a validated dataset cannot be exported."""


class InvalidSchemaError(DataQualityToolkitError):
    """
    Raised when the input dataset does not contain
    the required columns.
    """

    pass
