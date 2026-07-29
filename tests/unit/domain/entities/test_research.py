import pytest

from app.domain.entities.research import Research
from app.domain.enums.ai_provider import AIProvider
from app.domain.enums.workflow_status import WorkflowStatus
from app.domain.value_objects.article_id import ArticleId
from app.domain.value_objects.research_id import ResearchId


def create_research() -> Research:
    return Research(
        id=ResearchId.new(),
        article_id=ArticleId.new(),
        provider=AIProvider.OPENAI,
        prompt="Research AI trends",
    )


def test_create_research() -> None:
    research = create_research()

    assert research.workflow_status == WorkflowStatus.QUEUED


def test_empty_prompt_raises_error() -> None:
    with pytest.raises(ValueError):
        Research(
            id=ResearchId.new(),
            article_id=ArticleId.new(),
            provider=AIProvider.OPENAI,
            prompt="",
        )


def test_start_research() -> None:
    research = create_research()

    research.start()

    assert research.workflow_status == WorkflowStatus.RUNNING


def test_complete_research() -> None:
    research = create_research()

    research.complete()

    assert research.workflow_status == WorkflowStatus.COMPLETED
    assert research.completed_at is not None


def test_fail_research() -> None:
    research = create_research()

    research.fail("Timeout")

    assert research.workflow_status == WorkflowStatus.FAILED
    assert research.error_message == "Timeout"


def test_retry_research() -> None:
    research = create_research()

    research.retry()

    assert research.retry_count == 1
    assert research.workflow_status == WorkflowStatus.QUEUED


def test_add_citation() -> None:
    research = create_research()

    research.add_citation("https://example.com")

    assert len(research.citations) == 1


def test_update_tokens() -> None:
    research = create_research()

    research.update_token_usage(100, 250)

    assert research.total_tokens == 350


def test_update_execution_time() -> None:
    research = create_research()

    research.update_execution_time(1523)

    assert research.execution_time_ms == 1523
