"""Comprehensive tests for validators module."""

import pytest

from src.validators import (
    is_strong_password,
    is_valid_date,
    is_valid_email,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    sanitize_html,
)


class TestIsValidEmail:
    @pytest.mark.parametrize(
        "email",
        [
            "user@example.com",
            "first.last@domain.org",
            "user+tag@sub.domain.co",
            "a@b.cd",
            "user123@test.io",
        ],
    )
    def test_valid_emails(self, email):
        assert is_valid_email(email) is True

    @pytest.mark.parametrize(
        "email",
        [
            "",
            "missing-at.com",
            "@no-local.com",
            "user@",
            "user@.com",
            "user@domain",
            "user @domain.com",
        ],
    )
    def test_invalid_emails(self, email):
        assert is_valid_email(email) is False


class TestIsValidPhone:
    @pytest.mark.parametrize(
        "phone",
        [
            "1234567890",
            "+11234567890",
            "(123) 456-7890",
            "123-456-7890",
            "+1 234 567 8901",
        ],
    )
    def test_valid_phones(self, phone):
        assert is_valid_phone(phone) is True

    @pytest.mark.parametrize(
        "phone",
        [
            "",
            "123",
            "abcdefghij",
            "12345",
        ],
    )
    def test_invalid_phones(self, phone):
        assert is_valid_phone(phone) is False


class TestIsValidUrl:
    @pytest.mark.parametrize(
        "url",
        [
            "http://example.com",
            "https://example.com",
            "https://sub.domain.co",
            "https://example.com/path",
            "http://test.io/a/b/c",
        ],
    )
    def test_valid_urls(self, url):
        assert is_valid_url(url) is True

    @pytest.mark.parametrize(
        "url",
        [
            "",
            "ftp://example.com",
            "example.com",
            "http://",
            "://bad.com",
        ],
    )
    def test_invalid_urls(self, url):
        assert is_valid_url(url) is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Aa1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("lowercase1!") is False

    def test_no_lowercase(self):
        assert is_strong_password("UPPERCASE1!") is False

    def test_no_digit(self):
        assert is_strong_password("NoDigits!!") is False

    def test_no_special(self):
        assert is_strong_password("NoSpecial1") is False


class TestIsValidIp:
    @pytest.mark.parametrize(
        "ip",
        [
            "0.0.0.0",
            "127.0.0.1",
            "192.168.1.1",
            "255.255.255.255",
        ],
    )
    def test_valid_ips(self, ip):
        assert is_valid_ip(ip) is True

    @pytest.mark.parametrize(
        "ip",
        [
            "",
            "256.0.0.1",
            "1.2.3",
            "1.2.3.4.5",
            "01.02.03.04",
            "a.b.c.d",
            "-1.0.0.0",
        ],
    )
    def test_invalid_ips(self, ip):
        assert is_valid_ip(ip) is False


class TestIsValidDate:
    @pytest.mark.parametrize(
        "date_str",
        [
            "2024-01-01",
            "2024-02-29",
            "2023-12-31",
            "2000-02-29",
        ],
    )
    def test_valid_dates(self, date_str):
        assert is_valid_date(date_str) is True

    @pytest.mark.parametrize(
        "date_str",
        [
            "2024-13-01",
            "2024-00-01",
            "2024-01-32",
            "2023-02-29",
            "not-a-date",
            "2024/01/01",
        ],
    )
    def test_invalid_dates(self, date_str):
        assert is_valid_date(date_str) is False

    def test_unsupported_format(self):
        assert is_valid_date("01/01/2024", fmt="MM/DD/YYYY") is False

    def test_century_leap_year(self):
        assert is_valid_date("1900-02-29") is False
        assert is_valid_date("2000-02-29") is True


class TestSanitizeHtml:
    def test_ampersand(self):
        assert sanitize_html("a & b") == "a &amp; b"

    def test_angle_brackets(self):
        assert sanitize_html("<script>") == "&lt;script&gt;"

    def test_quotes(self):
        assert sanitize_html('say "hello"') == "say &quot;hello&quot;"

    def test_single_quotes(self):
        assert sanitize_html("it's") == "it&#x27;s"

    def test_no_special_chars(self):
        assert sanitize_html("plain text") == "plain text"

    def test_mixed(self):
        result = sanitize_html('<div class="a">&</div>')
        assert "&lt;" in result
        assert "&amp;" in result
        assert "&quot;" in result
