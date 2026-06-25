"""Shared utility helpers to reduce code duplication across modules."""

import os
import re
from typing import Any, Sequence, Type


def validate_type(value: Any, expected: Type, name: str = "argument") -> None:
    """Raise TypeError if value is not an instance of expected type."""
    if not isinstance(value, expected):
        raise TypeError(f"Expected {expected.__name__}, got {type(value).__name__}")


def validate_non_empty(values: Sequence, operation: str) -> None:
    """Raise ValueError if the sequence is empty."""
    if not values:
        raise ValueError(f"Cannot compute {operation} of empty list")


def validate_file_exists(filepath: str) -> None:
    """Raise FileNotFoundError if filepath does not point to an existing file."""
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")


def regex_match(value: str, pattern: str) -> bool:
    """Validate value as str then return whether it fully matches the pattern."""
    validate_type(value, str)
    return bool(re.match(pattern, value))
