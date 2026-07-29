"""
article.py
==========

Domain entity representing an editorial article.

The Article is the aggregate root of the editorial domain.

It encapsulates business state and behavior while relying on
value objects for identity and validation.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from app.domain.enums.article_status import ArticleStatus
from app.domain.value_objects.article_id import ArticleId
from app.domain.value_objects.author import Author
from app.domain.value_objects.slug import Slug
from app.domain.value_objects.tags import Tags
from app.domain.value_objects.url import Url


@dataclass(slots=True)
class Article:
    """
    Aggregate root representing an article.

    The entity owns the article lifecycle and business rules.
    """

    id: ArticleId
    title: str
    slug: Slug
    url: Url
    author: Author
    tags: Tags = field(default_factory=lambda: Tags(()))
    status: ArticleStatus = ArticleStatus.DISCOVERED

    def __post_init__(self) -> None:
        """
        Validate the article after construction.
        """
        self.title = self.title.strip()

        if not self.title:
            raise ValueError("Article title cannot be empty.")

    def start_research(self) -> None:
        """
        Transition article into the researching state.
        """
        self.status = ArticleStatus.RESEARCHING

    def mark_draft(self) -> None:
        """
        Mark article as draft.
        """
        self.status = ArticleStatus.DRAFT

    def approve(self) -> None:
        """
        Approve the article for publishing.
        """
        self.status = ArticleStatus.APPROVED

    def publish(self) -> None:
        """
        Publish the article.

        Business Rule:
        An article must be approved before it can be published.
        """
        if self.status != ArticleStatus.APPROVED:
            raise ValueError("Only approved articles can be published.")

        self.status = ArticleStatus.PUBLISHED

    def archive(self) -> None:
        """
        Archive the article.
        """
        self.status = ArticleStatus.ARCHIVED

    def add_tag(self, tag: str) -> None:
        """
        Add a tag to the article.

        Since Tags is immutable,
        replace it with a new instance.
        """
        self.tags = self.tags.add(tag)

    def remove_tag(self, tag: str) -> None:
        """
        Remove a tag from the article.
        """
        self.tags = self.tags.remove(tag)
