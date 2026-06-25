"""Tests for string_utils module."""

import pytest

from repo_g4ke2eel.string_utils import (
    camel_to_snake,
    capitalize_words,
    count_words,
    extract_emails,
    is_palindrome,
    reverse,
    slugify,
    snake_to_camel,
    truncate,
    word_frequency,
)


# --- reverse ---

class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"

    def test_type_error(self):
        with pytest.raises(TypeError):
            reverse(123)


# --- is_palindrome ---

class TestIsPalindrome:
    def test_simple(self):
        assert is_palindrome("racecar")

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama")

    def test_not_palindrome(self):
        assert not is_palindrome("hello")

    def test_empty(self):
        assert is_palindrome("")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_palindrome(123)


# --- capitalize_words ---

class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("python") == "Python"

    def test_type_error(self):
        with pytest.raises(TypeError):
            capitalize_words(123)


# --- truncate ---

class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncated(self):
        assert truncate("hello world", 8) == "hello..."

    def test_max_length_less_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            truncate("test", -1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            truncate(123, 5)


# --- count_words ---

class TestCountWords:
    def test_basic(self):
        assert count_words("hello world") == 2

    def test_empty(self):
        assert count_words("") == 0

    def test_extra_spaces(self):
        assert count_words("  hello   world  ") == 2

    def test_type_error(self):
        with pytest.raises(TypeError):
            count_words(123)


# --- word_frequency ---

class TestWordFrequency:
    def test_basic(self):
        result = word_frequency("the cat sat on the mat")
        assert result["the"] == 2
        assert result["cat"] == 1

    def test_empty(self):
        assert word_frequency("") == {}

    def test_with_punctuation(self):
        result = word_frequency("hello, hello! world.")
        assert result["hello"] == 2
        assert result["world"] == 1

    def test_type_error(self):
        with pytest.raises(TypeError):
            word_frequency(123)


# --- snake_to_camel ---

class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_multiple_parts(self):
        assert snake_to_camel("one_two_three") == "oneTwoThree"

    def test_type_error(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)


# --- camel_to_snake ---

class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_pascal_case(self):
        assert camel_to_snake("HelloWorld") == "hello_world"

    def test_type_error(self):
        with pytest.raises(TypeError):
            camel_to_snake(123)


# --- slugify ---

class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("  hello   world  ") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world") == "hello-world"

    def test_type_error(self):
        with pytest.raises(TypeError):
            slugify(123)


# --- extract_emails ---

class TestExtractEmails:
    def test_basic(self):
        text = "Contact us at hello@example.com or support@test.org"
        result = extract_emails(text)
        assert "hello@example.com" in result
        assert "support@test.org" in result

    def test_no_emails(self):
        assert extract_emails("no emails here") == []

    def test_type_error(self):
        with pytest.raises(TypeError):
            extract_emails(123)
