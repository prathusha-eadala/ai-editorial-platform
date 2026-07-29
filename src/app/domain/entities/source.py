"""
source.py
=========

Domain entity representing a content source.

A Source identifies where articles originate from, such as an
RSS feed, news API, website, or manual submission.

This entity contains metadata about the source and is independent
of any infrastructure implementation.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime

from app.domain.enums.source_type import SourceType
from app.domain.value_objects.url import Url


@dataclass(slots=True)
class Source:
    """
    Represents a content source.

    A source may be an RSS feed, website, news API,
    or manually curated source.
    """

    name: str
    source_type: SourceType
    url: Url

    description: str = ""
    enabled: bool = True

    polling_interval_minutes: int = 60

    discovered_articles: int = 0

    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    updated_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    def __post_init__(self) -> None:
        """
        Validate the source.
        """
        self.name = self.name.strip()

        if not self.name:
            raise ValueError("Source name cannot be empty.")

        if self.polling_interval_minutes <= 0:
            raise ValueError("Polling interval must be greater than zero.")

    # -------------------------------------------------
    # Source State
    # -------------------------------------------------

    def enable(self) -> None:
        """Enable the source."""
        self.enabled = True
        self.touch()

    def disable(self) -> None:
        """Disable the source."""
        self.enabled = False
        self.touch()

    # -------------------------------------------------
    # Statistics
    # -------------------------------------------------

    def increment_article_count(self) -> None:
        """Increment discovered article count."""
        self.discovered_articles += 1
        self.touch()

    # -------------------------------------------------
    # Metadata
    # -------------------------------------------------

    def update_description(self, description: str) -> None:
        """Update the source description."""
        self.description = description.strip()
        self.touch()

    def update_polling_interval(
        self,
        minutes: int,
    ) -> None:
        """Update polling frequency."""

        if minutes <= 0:
            raise ValueError("Polling interval must be positive.")

        self.polling_interval_minutes = minutes
        self.touch()

    def touch(self) -> None:
        """
        Update the last modified timestamp.
        """
        self.updated_at = datetime.now(UTC)
