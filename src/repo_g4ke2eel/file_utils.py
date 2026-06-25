"""File and path utility functions."""

import json
import os
from typing import Any, Dict, List, Optional


def read_text(filepath: str, encoding: str = "utf-8") -> str:
    """Read and return the contents of a text file."""
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, encoding=encoding) as f:
        return f.read()


def write_text(filepath: str, content: str, encoding: str = "utf-8") -> None:
    """Write content to a text file, creating directories as needed."""
    directory = os.path.dirname(filepath)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(filepath, "w", encoding=encoding) as f:
        f.write(content)


def read_json(filepath: str) -> Any:
    """Read and parse a JSON file."""
    text = read_text(filepath)
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise json.JSONDecodeError(
            f"Invalid JSON in {filepath}: {exc.msg}",
            exc.doc,
            exc.pos,
        ) from exc


def write_json(filepath: str, data: Any, indent: int = 2) -> None:
    """Write data to a JSON file."""
    try:
        content = json.dumps(data, indent=indent) + "\n"
    except (TypeError, ValueError) as exc:
        raise TypeError(
            f"Cannot serialize data to JSON for {filepath}: {exc}"
        ) from exc
    write_text(filepath, content)


def list_files(
    directory: str,
    extension: Optional[str] = None,
    recursive: bool = False,
) -> List[str]:
    """List files in a directory, optionally filtered by extension."""
    if not os.path.isdir(directory):
        raise NotADirectoryError(f"Not a directory: {directory}")
    files: List[str] = []
    if recursive:
        for root, _, filenames in os.walk(directory):
            for filename in filenames:
                if extension is None or filename.endswith(extension):
                    files.append(os.path.join(root, filename))
    else:
        for entry in os.listdir(directory):
            full_path = os.path.join(directory, entry)
            if os.path.isfile(full_path):
                if extension is None or entry.endswith(extension):
                    files.append(full_path)
    return sorted(files)


def file_size(filepath: str) -> int:
    """Return the size of a file in bytes."""
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return os.path.getsize(filepath)


def ensure_directory(path: str) -> str:
    """Create a directory (and parents) if it doesn't exist, return the path."""
    os.makedirs(path, exist_ok=True)
    return path


def safe_filename(name: str) -> str:
    """Sanitize a string for use as a filename."""
    if not isinstance(name, str):
        raise TypeError(f"Expected str, got {type(name).__name__}")
    keep = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-")
    sanitized = "".join(c if c in keep else "_" for c in name)
    sanitized = sanitized.strip("._")
    if not sanitized:
        raise ValueError("Filename is empty after sanitization")
    return sanitized
