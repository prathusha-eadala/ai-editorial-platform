"""
tags.py
=======

Immutable collection of article tags.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Tags:
    """Represents an immutable collection of tags."""

    values: tuple[str, ...]

    def __post_init__(self) -> None:
        """Normalize tags by trimming, lowercasing, removing duplicates, and sorting."""
        cleaned: tuple[str, ...] = tuple(
            sorted({tag.strip().lower() for tag in self.values if tag.strip()})
        )

        object.__setattr__(self, "values", cleaned)

    def contains(self, tag: str) -> bool:
        """Return True if the tag exists."""
        return tag.strip().lower() in self.values

    def add(self, tag: str) -> Tags:
        """Return a new Tags instance with the tag added."""
        return Tags(self.values + (tag,))

    def remove(self, tag: str) -> Tags:
        """Return a new Tags instance without the tag."""
        normalized = tag.strip().lower()
        return Tags(tuple(value for value in self.values if value != normalized))

    def __iter__(self) -> Iterator[str]:
        """Iterate over tags."""
        return iter(self.values)

    def __len__(self) -> int:
        """Return the number of tags."""
        return len(self.values)

    def __contains__(self, item: str) -> bool:
        """Support the 'in' operator."""
        return self.contains(item)
