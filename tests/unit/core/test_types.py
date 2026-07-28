from app.core.types import (
    Headers,
    JSONDict,
    RSSFeedURL,
)


def test_json_dict() -> None:
    value: JSONDict = {"name": "Editorial"}

    assert value["name"] == "Editorial"


def test_headers() -> None:
    headers: Headers = {
        "Authorization": "Bearer token",
    }

    assert "Authorization" in headers


def test_rss_url() -> None:
    url: RSSFeedURL = "https://news.example.com/rss"

    assert url.startswith("https://")
