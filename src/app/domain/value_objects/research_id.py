"""
research_id.py
==============

Unique identifier for a research execution.
"""

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass(frozen=True, slots=True)
class ResearchId:
    """
    Immutable identifier for Research.
    """

    value: UUID

    @classmethod
    def new(cls) -> ResearchId:
        """Create a new identifier."""
        return cls(uuid4())

    @classmethod
    def from_string(cls, value: str) -> ResearchId:
        """Create from UUID string."""
        return cls(UUID(value))

    def __str__(self) -> str:
        return str(self.value)
