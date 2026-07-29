import pytest

from app.domain.value_objects.url import Url


def test_create_valid_https_url() -> None:
    url = Url("https://openai.com")

    assert str(url) == "https://openai.com"


def test_create_valid_http_url() -> None:
    url = Url("http://example.com/news")

    assert url.scheme == "http"


def test_extract_host() -> None:
    url = Url("https://news.google.com/world")

    assert url.host == "news.google.com"


def test_extract_path() -> None:
    url = Url("https://example.com/articles/latest")

    assert url.path == "/articles/latest"


@pytest.mark.parametrize(
    "value",
    [
        "",
        "google.com",
        "ftp://example.com",
        "mailto:test@example.com",
        "https://",
    ],
)
def test_invalid_urls_raise_value_error(value: str) -> None:
    with pytest.raises(ValueError):
        Url(value)
