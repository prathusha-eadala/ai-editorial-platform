"""
article_id.py
=============

Domain value object representing the unique identifier of an article.

This class wraps a UUID to provide:
- Strong typing (prevents passing arbitrary UUIDs or strings)
- Immutability
- Validation
- Helper factory methods

The ArticleId is used as the identity of the Article aggregate.
"""

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass(frozen=True, slots=True)
class ArticleId:
    """
    Immutable identifier for an Article.

    Using a dedicated value object instead of UUID directly
    improves readability and type safety.
    """

    value: UUID

    @classmethod
    def new(cls) -> ArticleId:
        """
        Create a new unique ArticleId.

        Returns:
            ArticleId: Newly generated identifier.
        """
        return cls(uuid4())

    @classmethod
    def from_string(cls, value: str) -> ArticleId:
        """
        Create an ArticleId from its string representation.

        Args:
            value: UUID string.

        Returns:
            ArticleId

        Raises:
            ValueError: If the UUID string is invalid.
        """
        return cls(UUID(value))

    def __str__(self) -> str:
        """Return the UUID as a string."""
        return str(self.value)
