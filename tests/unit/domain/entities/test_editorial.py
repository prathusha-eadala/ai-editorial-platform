import pytest

from app.domain.entities.editorial import Editorial
from app.domain.enums.content_type import ContentType
from app.domain.enums.language import Language
from app.domain.enums.publication_status import PublicationStatus
from app.domain.enums.review_status import ReviewStatus
from app.domain.value_objects.article_id import ArticleId
from app.domain.value_objects.editorial_id import EditorialId
from app.domain.value_objects.research_id import ResearchId
from app.domain.value_objects.slug import Slug
from app.domain.value_objects.tags import Tags


def create_editorial() -> Editorial:
    return Editorial(
        id=EditorialId.new(),
        article_id=ArticleId.new(),
        research_id=ResearchId.new(),
        title="AI in Healthcare",
        slug=Slug.from_title("AI in Healthcare"),
        content="Editorial body",
        tags=Tags(("ai", "healthcare")),
        language=Language.ENGLISH,
        content_type=ContentType.BLOG,
    )


def test_create_editorial() -> None:
    editorial = create_editorial()

    assert editorial.review_status == ReviewStatus.PENDING
    assert editorial.publication_status == PublicationStatus.DRAFT


def test_empty_title_raises_error() -> None:
    with pytest.raises(ValueError):
        Editorial(
            id=EditorialId.new(),
            article_id=ArticleId.new(),
            research_id=ResearchId.new(),
            title="",
            slug=Slug.from_title("Invalid"),
            content="Content",
        )


def test_empty_content_raises_error() -> None:
    with pytest.raises(ValueError):
        Editorial(
            id=EditorialId.new(),
            article_id=ArticleId.new(),
            research_id=ResearchId.new(),
            title="Title",
            slug=Slug.from_title("Title"),
            content="",
        )


def test_approve_editorial() -> None:
    editorial = create_editorial()

    editorial.approve()

    assert editorial.review_status == ReviewStatus.APPROVED
    assert editorial.reviewed_at is not None


def test_publish_editorial() -> None:
    editorial = create_editorial()

    editorial.approve()
    editorial.publish()

    assert editorial.publication_status == PublicationStatus.PUBLISHED
    assert editorial.published_at is not None


def test_publish_without_approval_raises_error() -> None:
    editorial = create_editorial()

    with pytest.raises(ValueError):
        editorial.publish()


def test_schedule_editorial() -> None:
    editorial = create_editorial()

    editorial.approve()
    editorial.schedule()

    assert editorial.publication_status == PublicationStatus.SCHEDULED


def test_add_tag() -> None:
    editorial = create_editorial()

    editorial.add_tag("technology")

    assert "technology" in editorial.tags


def test_remove_tag() -> None:
    editorial = create_editorial()

    editorial.remove_tag("healthcare")

    assert "healthcare" not in editorial.tags
