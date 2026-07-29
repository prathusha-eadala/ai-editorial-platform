"""
slug.py
=======

SEO friendly slug value object.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

_SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


@dataclass(frozen=True, slots=True)
class Slug:
    """Represents a validated SEO slug."""

    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError("Slug cannot be empty.")

        if not _SLUG_PATTERN.fullmatch(self.value):
            raise ValueError("Slug must contain only lowercase letters, numbers and hyphens.")

    @classmethod
    def from_title(cls, title: str) -> Slug:
        """
        Generate a slug from a title.
        """
        slug = title.lower()

        slug = re.sub(r"[^a-z0-9]+", "-", slug)

        slug = slug.strip("-")

        slug = re.sub(r"-{2,}", "-", slug)

        return cls(slug)

    def __str__(self) -> str:
        return self.value
