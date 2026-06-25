"""Tests for file_utils module."""

import json
import os
import tempfile

import pytest

from repo_g4ke2eel.file_utils import (
    ensure_directory,
    file_size,
    list_files,
    read_json,
    read_text,
    safe_filename,
    write_json,
    write_text,
)


@pytest.fixture
def tmp_dir():
    with tempfile.TemporaryDirectory() as d:
        yield d


# --- read_text / write_text ---

class TestReadWriteText:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        write_text(path, "hello world")
        assert read_text(path) == "hello world"

    def test_read_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError):
            read_text("/tmp/nonexistent_file_xyz_123.txt")

    def test_write_creates_directories(self, tmp_dir):
        path = os.path.join(tmp_dir, "sub", "dir", "file.txt")
        write_text(path, "nested")
        assert read_text(path) == "nested"

    def test_write_no_directory_prefix(self, tmp_dir):
        orig = os.getcwd()
        os.chdir(tmp_dir)
        try:
            write_text("bare.txt", "content")
            assert read_text("bare.txt") == "content"
        finally:
            os.chdir(orig)


# --- read_json / write_json ---

class TestReadWriteJson:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.json")
        data = {"key": "value", "count": 42}
        write_json(path, data)
        assert read_json(path) == data

    def test_read_invalid_json(self, tmp_dir):
        path = os.path.join(tmp_dir, "bad.json")
        write_text(path, "not valid json{{{")
        with pytest.raises(json.JSONDecodeError, match="Invalid JSON in"):
            read_json(path)

    def test_write_unserializable_data(self, tmp_dir):
        path = os.path.join(tmp_dir, "bad.json")
        with pytest.raises(TypeError, match="Cannot serialize data to JSON"):
            write_json(path, {1, 2, 3})


# --- list_files ---

class TestListFiles:
    def test_list_all(self, tmp_dir):
        write_text(os.path.join(tmp_dir, "a.txt"), "a")
        write_text(os.path.join(tmp_dir, "b.py"), "b")
        result = list_files(tmp_dir)
        assert len(result) == 2

    def test_filter_extension(self, tmp_dir):
        write_text(os.path.join(tmp_dir, "a.txt"), "a")
        write_text(os.path.join(tmp_dir, "b.py"), "b")
        result = list_files(tmp_dir, extension=".txt")
        assert len(result) == 1
        assert result[0].endswith("a.txt")

    def test_recursive(self, tmp_dir):
        os.makedirs(os.path.join(tmp_dir, "sub"))
        write_text(os.path.join(tmp_dir, "a.txt"), "a")
        write_text(os.path.join(tmp_dir, "sub", "b.txt"), "b")
        result = list_files(tmp_dir, recursive=True)
        assert len(result) == 2

    def test_recursive_with_extension_filter(self, tmp_dir):
        os.makedirs(os.path.join(tmp_dir, "sub"))
        write_text(os.path.join(tmp_dir, "a.txt"), "a")
        write_text(os.path.join(tmp_dir, "sub", "b.py"), "b")
        result = list_files(tmp_dir, extension=".txt", recursive=True)
        assert len(result) == 1

    def test_non_recursive_skips_directories(self, tmp_dir):
        os.makedirs(os.path.join(tmp_dir, "subdir"))
        write_text(os.path.join(tmp_dir, "a.txt"), "a")
        result = list_files(tmp_dir)
        assert len(result) == 1

    def test_nonexistent_dir_raises(self):
        with pytest.raises(NotADirectoryError):
            list_files("/tmp/nonexistent_dir_xyz_123")


# --- file_size ---

class TestFileSize:
    def test_returns_size(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        write_text(path, "12345")
        assert file_size(path) == 5

    def test_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError):
            file_size("/tmp/nonexistent_file_xyz_123.txt")


# --- ensure_directory ---

class TestEnsureDirectory:
    def test_creates_directory(self, tmp_dir):
        path = os.path.join(tmp_dir, "new", "dir")
        result = ensure_directory(path)
        assert os.path.isdir(result)
        assert result == path

    def test_existing_directory(self, tmp_dir):
        result = ensure_directory(tmp_dir)
        assert result == tmp_dir


# --- safe_filename ---

class TestSafeFilename:
    def test_clean_name(self):
        assert safe_filename("hello.txt") == "hello.txt"

    def test_sanitizes_special_chars(self):
        assert safe_filename("he llo/wo:rld") == "he_llo_wo_rld"

    def test_strips_leading_trailing(self):
        assert safe_filename("...test...") == "test"

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty after sanitization"):
            safe_filename("///")

    def test_type_error(self):
        with pytest.raises(TypeError):
            safe_filename(123)
