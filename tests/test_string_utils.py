"""Comprehensive tests for string_utils module."""

import pytest

from src.string_utils import (
    camel_to_snake,
    capitalize_words,
    count_consonants,
    count_vowels,
    is_palindrome,
    reverse_string,
    slugify,
    snake_to_camel,
    truncate,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"


class TestIsPalindrome:
    def test_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("race car") is True

    def test_mixed_case(self):
        assert is_palindrome("RaceCar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty(self):
        assert is_palindrome("") is True


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty(self):
        assert capitalize_words("") == ""


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_uppercase(self):
        assert count_vowels("HELLO") == 2


class TestCountConsonants:
    def test_basic(self):
        assert count_consonants("hello") == 3

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_with_spaces(self):
        assert count_consonants("hi there") == 4


class TestTruncate:
    def test_short_string(self):
        assert truncate("hi", 10) == "hi"

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_truncated(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="~") == "hello w~"


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_extra_spaces(self):
        assert slugify("  spaced  out  ") == "spaced-out"


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_multiple_words(self):
        assert camel_to_snake("myVariableName") == "my_variable_name"

    def test_single_word(self):
        assert camel_to_snake("lower") == "lower"

    def test_starts_upper(self):
        assert camel_to_snake("PascalCase") == "pascal_case"


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("snake_case") == "snakeCase"

    def test_multiple_words(self):
        assert snake_to_camel("my_variable_name") == "myVariableName"

    def test_single_word(self):
        assert snake_to_camel("lower") == "lower"
