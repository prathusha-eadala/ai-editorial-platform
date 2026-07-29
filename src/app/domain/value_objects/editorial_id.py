"""
editorial_id.py
===============

Unique identifier for an Editorial.
"""

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass(frozen=True, slots=True)
class EditorialId:
    """
    Immutable identifier for an Editorial.
    """

    value: UUID

    @classmethod
    def new(cls) -> EditorialId:
        """Create a new EditorialId."""
        return cls(uuid4())

    @classmethod
    def from_string(cls, value: str) -> EditorialId:
        """Create from UUID string."""
        return cls(UUID(value))

    def __str__(self) -> str:
        return str(self.value)
