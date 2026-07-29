"""
article_builder.py
==================

Test Data Builder for the Article entity.

Provides sensible defaults while allowing tests to override
only the fields they care about.
"""

from __future__ import annotations

from app.domain.entities.article import Article
from app.domain.enums.article_status import ArticleStatus
from app.domain.value_objects.article_id import ArticleId
from app.domain.value_objects.author import Author
from app.domain.value_objects.slug import Slug
from app.domain.value_objects.tags import Tags
from app.domain.value_objects.url import Url


class ArticleBuilder:
    """Builder for constructing Article test instances."""

    def __init__(self) -> None:
        self._id = ArticleId.new()
        self._title = "AI is changing software engineering"
        self._slug = Slug.from_title(self._title)
        self._url = Url("https://example.com/articles/1")
        self._author = Author("OpenAI")
        self._tags = Tags(("ai", "engineering"))
        self._status = ArticleStatus.DRAFT

    def with_title(self, title: str) -> ArticleBuilder:
        self._title = title
        self._slug = Slug.from_title(title)
        return self

    def with_status(
        self,
        status: ArticleStatus,
    ) -> ArticleBuilder:
        self._status = status
        return self

    def build(self) -> Article:
        return Article(
            id=self._id,
            title=self._title,
            slug=self._slug,
            url=self._url,
            author=self._author,
            tags=self._tags,
            status=self._status,
        )
