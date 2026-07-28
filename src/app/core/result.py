"""
result.py
=========

Provides a generic Result type for representing the outcome of operations.

Purpose
-------
Avoids using exceptions for expected business failures while providing
strong typing and rich error information.

Design
------
A Result contains either:
    - a value (success)
    - an ErrorInfo (failure)

Never both.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ErrorInfo:
    """
    Represents structured information about an operation failure.
    """

    code: str
    message: str
    retryable: bool = False
    cause: Exception | None = None


@dataclass(frozen=True, slots=True)
class Result[T]:
    """
    Represents the outcome of an operation.

    A Result is either:

    - Success(value)
    - Failure(error)

    Never both.
    """

    value: T | None = None
    error: ErrorInfo | None = None

    def __post_init__(self) -> None:
        """
        Validate that exactly one of value or error is provided.
        """
        has_value = self.value is not None
        has_error = self.error is not None

        if has_value == has_error:
            raise ValueError("Result must contain either a value or an error.")

    @property
    def is_success(self) -> bool:
        """
        Return True if the operation succeeded.
        """
        return self.error is None

    @property
    def is_failure(self) -> bool:
        """
        Return True if the operation failed.
        """
        return self.error is not None

    @classmethod
    def success(cls, value: T) -> Result[T]:
        """
        Create a successful Result.
        """
        return cls(value=value)

    @classmethod
    def failure(
        cls,
        *,
        code: str,
        message: str,
        retryable: bool = False,
        cause: Exception | None = None,
    ) -> Result[T]:
        """
        Create a failed Result.
        """
        return cls(
            error=ErrorInfo(
                code=code,
                message=message,
                retryable=retryable,
                cause=cause,
            )
        )

    def unwrap(self) -> T:
        """
        Return the success value.

        Raises
        ------
        ValueError
            If the Result represents a failure.
        """
        if self.error is not None:
            raise ValueError(self.error.message)

        assert self.value is not None
        return self.value

    def unwrap_or(self, default: T) -> T:
        """
        Return the contained value or a default.
        """
        if self.is_success:
            assert self.value is not None
            return self.value

        return default

    def unwrap_or_else(
        self,
        factory: Callable[[ErrorInfo], T],
    ) -> T:
        """
        Return the contained value or compute a default.
        """
        if self.is_success:
            assert self.value is not None
            return self.value

        assert self.error is not None
        return factory(self.error)

    def __bool__(self) -> bool:
        """
        Allow truthiness checks.
        """
        return self.is_success

    def __repr__(self) -> str:
        """
        Return a readable representation.
        """
        if self.is_success:
            return f"Result(success={self.value!r})"

        assert self.error is not None
        return f"Result(failure={self.error.code!r}, message={self.error.message!r})"
