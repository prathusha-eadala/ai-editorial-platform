import pytest

from app.core.result import ErrorInfo, Result


def test_success_result() -> None:
    result = Result.success("Editorial")

    assert result.is_success
    assert not result.is_failure
    assert result.unwrap() == "Editorial"


def test_failure_result() -> None:
    result = Result.failure(
        code="RSS001",
        message="RSS feed unavailable",
        retryable=True,
    )

    assert result.is_failure
    assert not result.is_success

    assert result.error is not None
    assert result.error.code == "RSS001"
    assert result.error.retryable


def test_unwrap_failure() -> None:
    result = Result.failure(
        code="LLM001",
        message="OpenAI timeout",
    )

    with pytest.raises(ValueError):
        result.unwrap()


def test_result_cannot_have_both_value_and_error() -> None:
    with pytest.raises(ValueError):
        Result(
            value="hello",
            error=ErrorInfo(
                code="TEST001",
                message="Failure",
            ),
        )
