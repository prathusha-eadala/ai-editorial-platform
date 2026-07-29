"""
url.py
======

Domain value object representing a validated URL.
"""

from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import urlparse


@dataclass(frozen=True, slots=True)
class Url:
    """Represents a validated URL."""

    value: str

    def __post_init__(self) -> None:
        parsed = urlparse(self.value)

        if parsed.scheme not in {"http", "https"}:
            raise ValueError("URL must use the HTTP or HTTPS scheme.")

        if not parsed.netloc:
            raise ValueError("URL must contain a valid host.")

    @property
    def host(self) -> str:
        """Return the hostname."""
        return urlparse(self.value).netloc

    @property
    def path(self) -> str:
        """Return the URL path."""
        return urlparse(self.value).path

    @property
    def scheme(self) -> str:
        """Return the URL scheme."""
        return urlparse(self.value).scheme

    def __str__(self) -> str:
        return self.value
