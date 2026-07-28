"""
metrics.py
==========

Simple application metrics.

Purpose
-------
Provides lightweight counters and timers.

This module will later integrate with Prometheus
or OpenTelemetry.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.core.clock import Clock


@dataclass(slots=True)
class Timer:
    """
    Measures elapsed execution time.
    """

    start_time: float

    @classmethod
    def start(cls) -> Timer:
        """
        Start a new timer.
        """
        return cls(start_time=Clock.utcnow().timestamp())

    def elapsed_seconds(self) -> float:
        """
        Return elapsed time in seconds.
        """
        return Clock.utcnow().timestamp() - self.start_time
