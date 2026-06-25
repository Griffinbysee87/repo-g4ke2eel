"""Tests for common shared utility helpers."""

import os
import tempfile

import pytest

from repo_g4ke2eel.common import (
    regex_match,
    validate_file_exists,
    validate_non_empty,
    validate_type,
)


class TestValidateType:
    def test_passes_for_correct_type(self):
        validate_type("hello", str)
        validate_type(42, int)
        validate_type(3.14, float)

    def test_raises_for_wrong_type(self):
        with pytest.raises(TypeError, match="Expected str, got int"):
            validate_type(123, str)

    def test_raises_with_correct_message(self):
        with pytest.raises(TypeError, match="Expected int, got float"):
            validate_type(3.14, int)


class TestValidateNonEmpty:
    def test_passes_for_non_empty(self):
        validate_non_empty([1, 2, 3], "mean")

    def test_raises_for_empty_list(self):
        with pytest.raises(ValueError, match="Cannot compute mean of empty list"):
            validate_non_empty([], "mean")

    def test_raises_with_operation_name(self):
        with pytest.raises(ValueError, match="Cannot compute median of empty list"):
            validate_non_empty([], "median")


class TestValidateFileExists:
    def test_passes_for_existing_file(self):
        with tempfile.NamedTemporaryFile() as f:
            validate_file_exists(f.name)

    def test_raises_for_missing_file(self):
        with pytest.raises(FileNotFoundError, match="File not found"):
            validate_file_exists("/nonexistent/path/to/file.txt")


class TestRegexMatch:
    def test_returns_true_for_match(self):
        assert regex_match("hello@example.com", r"^[a-z]+@[a-z]+\.[a-z]+$")

    def test_returns_false_for_no_match(self):
        assert not regex_match("not-an-email", r"^[a-z]+@[a-z]+\.[a-z]+$")

    def test_raises_for_non_string(self):
        with pytest.raises(TypeError, match="Expected str, got int"):
            regex_match(123, r".*")
