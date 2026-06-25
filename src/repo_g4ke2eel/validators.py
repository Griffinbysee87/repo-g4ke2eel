"""Validation utility functions."""

import re
from typing import Optional

from repo_g4ke2eel.common import regex_match, validate_type


def is_valid_email(email: str) -> bool:
    """Check whether the string is a valid email address."""
    return regex_match(email, r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def is_valid_url(url: str) -> bool:
    """Check whether the string is a valid URL."""
    return regex_match(url, r"^https?://[^\s/$.?#].[^\s]*$")


def is_valid_ipv4(ip: str) -> bool:
    """Check whether the string is a valid IPv4 address."""
    validate_type(ip, str)
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if part != str(num):
            return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Check whether the string is a valid phone number (basic US format)."""
    validate_type(phone, str)
    cleaned = re.sub(r"[\s\-\(\)\.]", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r"^\d{10}$", cleaned))


def is_strong_password(password: str, min_length: int = 8) -> bool:
    """Check whether a password meets strength requirements."""
    validate_type(password, str)
    if len(password) < min_length:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def validate_range(
    value: float,
    min_val: Optional[float] = None,
    max_val: Optional[float] = None,
) -> bool:
    """Check whether a numeric value is within an optional range."""
    if not isinstance(value, (int, float)):
        raise TypeError(f"Expected numeric type, got {type(value).__name__}")
    if min_val is not None and value < min_val:
        return False
    if max_val is not None and value > max_val:
        return False
    return True


def is_valid_hex_color(color: str) -> bool:
    """Check whether a string is a valid hex color (#RGB or #RRGGBB)."""
    return regex_match(color, r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def is_valid_credit_card(number: str) -> bool:
    """Validate a credit card number using the Luhn algorithm."""
    validate_type(number, str)
    cleaned = number.replace(" ", "").replace("-", "")
    if not cleaned.isdigit() or len(cleaned) < 13 or len(cleaned) > 19:
        return False
    digits = [int(d) for d in cleaned]
    digits.reverse()
    total = 0
    for i, d in enumerate(digits):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0
