"""
clock.py
========

Centralized time provider for the AI Editorial Platform.

Purpose
-------
Provides a single source of truth for timestamps used throughout
the application.

Design
------
Always returns timezone-aware UTC datetimes.

Benefits
--------
- Easier unit testing
- Consistent timestamps
- UTC everywhere
"""

from __future__ import annotations

from datetime import UTC, datetime


class Clock:
    """
    Provides centralized access to application time.
    """

    @staticmethod
    def utcnow() -> datetime:
        """
        Return the current UTC datetime.

        Returns
        -------
        datetime
            Timezone-aware UTC datetime.
        """
        return datetime.now(UTC)

    @staticmethod
    def iso_timestamp() -> str:
        """
        Return the current UTC timestamp in ISO 8601 format.
        """
        return Clock.utcnow().isoformat()

    @staticmethod
    def unix_timestamp() -> int:
        """
        Return the current Unix timestamp.
        """
        return int(Clock.utcnow().timestamp())
