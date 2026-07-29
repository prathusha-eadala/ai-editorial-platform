import pytest

from app.domain.entities.source import Source
from app.domain.enums.source_type import SourceType
from app.domain.value_objects.url import Url


def create_source() -> Source:
    return Source(
        name="Reuters RSS",
        source_type=SourceType.RSS,
        url=Url("https://www.reuters.com/rss"),
    )


def test_create_source() -> None:
    source = create_source()

    assert source.enabled
    assert source.discovered_articles == 0


def test_empty_name_raises_error() -> None:
    with pytest.raises(ValueError):
        Source(
            name="",
            source_type=SourceType.RSS,
            url=Url("https://example.com"),
        )


def test_disable_source() -> None:
    source = create_source()

    source.disable()

    assert not source.enabled


def test_enable_source() -> None:
    source = create_source()

    source.disable()
    source.enable()

    assert source.enabled


def test_increment_article_count() -> None:
    source = create_source()

    source.increment_article_count()

    assert source.discovered_articles == 1


def test_update_description() -> None:
    source = create_source()

    source.update_description("Global news feed")

    assert source.description == "Global news feed"


def test_update_polling_interval() -> None:
    source = create_source()

    source.update_polling_interval(30)

    assert source.polling_interval_minutes == 30


def test_invalid_polling_interval() -> None:
    source = create_source()

    with pytest.raises(ValueError):
        source.update_polling_interval(0)
