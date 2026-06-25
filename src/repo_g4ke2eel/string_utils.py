"""String utility functions."""

import re
from typing import Dict, List

from repo_g4ke2eel.common import validate_type


def reverse(s: str) -> str:
    """Return the reversed string."""
    validate_type(s, str)
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check whether the string is a palindrome (case-insensitive, alphanumeric only)."""
    validate_type(s, str)
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    validate_type(s, str)
    return " ".join(word.capitalize() for word in s.split(" "))


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to max_length characters, appending suffix if truncated."""
    validate_type(s, str)
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(s) <= max_length:
        return s
    if max_length <= len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def count_words(s: str) -> int:
    """Count the number of words in a string."""
    validate_type(s, str)
    words = s.split()
    return len(words)


def word_frequency(s: str) -> Dict[str, int]:
    """Return a dictionary mapping each word (lowercased) to its frequency."""
    validate_type(s, str)
    freq: Dict[str, int] = {}
    for word in s.lower().split():
        cleaned = re.sub(r"[^a-zA-Z0-9]", "", word)
        if cleaned:
            freq[cleaned] = freq.get(cleaned, 0) + 1
    return freq


def snake_to_camel(s: str) -> str:
    """Convert a snake_case string to camelCase."""
    validate_type(s, str)
    parts = s.split("_")
    if not parts:
        return s
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def camel_to_snake(s: str) -> str:
    """Convert a camelCase string to snake_case."""
    validate_type(s, str)
    result = re.sub(r"([A-Z])", r"_\1", s)
    return result.lower().lstrip("_")


def slugify(s: str) -> str:
    """Convert a string into a URL-friendly slug."""
    validate_type(s, str)
    s = s.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def extract_emails(s: str) -> List[str]:
    """Extract all email addresses from a string."""
    validate_type(s, str)
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, s)
