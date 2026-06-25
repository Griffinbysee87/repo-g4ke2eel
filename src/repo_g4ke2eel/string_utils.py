"""String utility functions."""

import re
from typing import Dict, List


def reverse(s: str) -> str:
    """Return the reversed string."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check whether the string is a palindrome (case-insensitive, alphanumeric only)."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    return " ".join(word.capitalize() for word in s.split(" "))


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to max_length characters, appending suffix if truncated."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(s) <= max_length:
        return s
    if max_length <= len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def count_words(s: str) -> int:
    """Count the number of words in a string."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    words = s.split()
    return len(words)


def word_frequency(s: str) -> Dict[str, int]:
    """Return a dictionary mapping each word (lowercased) to its frequency."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    freq: Dict[str, int] = {}
    for word in s.lower().split():
        cleaned = re.sub(r"[^a-zA-Z0-9]", "", word)
        if cleaned:
            freq[cleaned] = freq.get(cleaned, 0) + 1
    return freq


def snake_to_camel(s: str) -> str:
    """Convert a snake_case string to camelCase."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    parts = s.split("_")
    if not parts:
        return s
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def camel_to_snake(s: str) -> str:
    """Convert a camelCase string to snake_case."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    result = re.sub(r"([A-Z])", r"_\1", s)
    return result.lower().lstrip("_")


def slugify(s: str) -> str:
    """Convert a string into a URL-friendly slug."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    s = s.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def extract_emails(s: str) -> List[str]:
    """Extract all email addresses from a string."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, s)
