"""
author.py
=========

Author value object.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Author:
    """Represents an article author."""

    name: str

    def __post_init__(self) -> None:
        cleaned = self.name.strip()

        if not cleaned:
            raise ValueError("Author name cannot be empty.")

        object.__setattr__(self, "name", cleaned)

    def __str__(self) -> str:
        return self.name
