"""Tests for validators module."""

import pytest

from repo_g4ke2eel.validators import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    validate_range,
)


# --- is_valid_email ---

class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com")

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@domain.co.uk")

    def test_invalid_no_at(self):
        assert not is_valid_email("userexample.com")

    def test_invalid_no_domain(self):
        assert not is_valid_email("user@")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


# --- is_valid_url ---

class TestIsValidUrl:
    def test_http(self):
        assert is_valid_url("http://example.com")

    def test_https(self):
        assert is_valid_url("https://example.com/path?q=1")

    def test_invalid_no_scheme(self):
        assert not is_valid_url("example.com")

    def test_invalid_ftp(self):
        assert not is_valid_url("ftp://example.com")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_url(42)


# --- is_valid_ipv4 ---

class TestIsValidIpv4:
    def test_valid(self):
        assert is_valid_ipv4("192.168.1.1")

    def test_valid_zeros(self):
        assert is_valid_ipv4("0.0.0.0")

    def test_valid_max(self):
        assert is_valid_ipv4("255.255.255.255")

    def test_invalid_out_of_range(self):
        assert not is_valid_ipv4("256.1.1.1")

    def test_invalid_too_few_octets(self):
        assert not is_valid_ipv4("192.168.1")

    def test_invalid_leading_zero(self):
        assert not is_valid_ipv4("192.168.01.1")

    def test_invalid_letters(self):
        assert not is_valid_ipv4("abc.def.ghi.jkl")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_ipv4(192)


# --- is_valid_phone ---

class TestIsValidPhone:
    def test_ten_digit(self):
        assert is_valid_phone("5551234567")

    def test_formatted(self):
        assert is_valid_phone("(555) 123-4567")

    def test_with_country_code_plus(self):
        assert is_valid_phone("+1 555 123 4567")

    def test_with_country_code_no_plus(self):
        assert is_valid_phone("15551234567")

    def test_invalid_short(self):
        assert not is_valid_phone("12345")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_phone(5551234567)


# --- is_strong_password ---

class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass")

    def test_too_short(self):
        assert not is_strong_password("Sh0!t")

    def test_no_uppercase(self):
        assert not is_strong_password("lowercase1!")

    def test_no_lowercase(self):
        assert not is_strong_password("UPPERCASE1!")

    def test_no_digit(self):
        assert not is_strong_password("NoDigits!")

    def test_no_special(self):
        assert not is_strong_password("NoSpecial1")

    def test_custom_min_length(self):
        assert is_strong_password("Ab1!", min_length=4)
        assert not is_strong_password("Ab1!", min_length=5)

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_strong_password(12345)


# --- validate_range ---

class TestValidateRange:
    def test_within(self):
        assert validate_range(5, min_val=0, max_val=10)

    def test_below_min(self):
        assert not validate_range(-1, min_val=0)

    def test_above_max(self):
        assert not validate_range(11, max_val=10)

    def test_no_bounds(self):
        assert validate_range(999)

    def test_type_error(self):
        with pytest.raises(TypeError):
            validate_range("not a number")


# --- is_valid_hex_color ---

class TestIsValidHexColor:
    def test_six_digit(self):
        assert is_valid_hex_color("#FF00AA")

    def test_three_digit(self):
        assert is_valid_hex_color("#abc")

    def test_invalid_no_hash(self):
        assert not is_valid_hex_color("FF00AA")

    def test_invalid_length(self):
        assert not is_valid_hex_color("#FF00A")

    def test_invalid_chars(self):
        assert not is_valid_hex_color("#GGGGGG")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_hex_color(123)


# --- is_valid_credit_card ---

class TestIsValidCreditCard:
    def test_valid_visa(self):
        assert is_valid_credit_card("4111111111111111")

    def test_valid_with_spaces(self):
        assert is_valid_credit_card("4111 1111 1111 1111")

    def test_valid_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111")

    def test_invalid_number(self):
        assert not is_valid_credit_card("1234567890123456")

    def test_too_short(self):
        assert not is_valid_credit_card("123456")

    def test_non_numeric(self):
        assert not is_valid_credit_card("abcdefghijklm")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_credit_card(4111111111111111)
