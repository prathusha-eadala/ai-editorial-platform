import pytest

from app.domain.entities.article import Article
from app.domain.enums.article_status import ArticleStatus
from app.domain.value_objects.article_id import ArticleId
from app.domain.value_objects.author import Author
from app.domain.value_objects.slug import Slug
from app.domain.value_objects.tags import Tags
from app.domain.value_objects.url import Url


def create_article() -> Article:
    return Article(
        id=ArticleId.new(),
        title="AI Engineering",
        slug=Slug.from_title("AI Engineering"),
        url=Url("https://example.com/article"),
        author=Author("OpenAI"),
        tags=Tags(("ai",)),
    )


def test_create_article() -> None:
    article = create_article()

    assert article.title == "AI Engineering"
    assert article.status == ArticleStatus.DISCOVERED


def test_publish_article() -> None:
    article = create_article()

    article.approve()
    article.publish()

    assert article.status == ArticleStatus.PUBLISHED


def test_publish_without_approval_raises_error() -> None:
    article = create_article()

    with pytest.raises(ValueError):
        article.publish()


def test_add_tag() -> None:
    article = create_article()

    article.add_tag("python")

    assert "python" in article.tags


def test_remove_tag() -> None:
    article = create_article()

    article.add_tag("python")
    article.remove_tag("python")

    assert "python" not in article.tags
