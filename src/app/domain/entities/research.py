"""
research.py
===========

Represents AI research performed for an article.

Research stores the AI prompt,
response,
citations,
execution metadata,
and workflow state.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime

from app.domain.enums.ai_provider import AIProvider
from app.domain.enums.workflow_status import WorkflowStatus
from app.domain.value_objects.article_id import ArticleId
from app.domain.value_objects.research_id import ResearchId


@dataclass(slots=True)
class Research:
    """
    Represents one research execution.

    Every execution has its own identity,
    allowing multiple research runs
    for the same article.
    """

    id: ResearchId

    article_id: ArticleId

    provider: AIProvider

    prompt: str

    raw_response: str = ""

    summary: str = ""

    citations: list[str] = field(default_factory=list)

    workflow_status: WorkflowStatus = WorkflowStatus.QUEUED

    prompt_tokens: int = 0

    completion_tokens: int = 0

    total_tokens: int = 0

    execution_time_ms: int = 0

    retry_count: int = 0

    error_message: str | None = None

    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    completed_at: datetime | None = None

    def __post_init__(self) -> None:
        """
        Validate required fields.
        """

        self.prompt = self.prompt.strip()

        if not self.prompt:
            raise ValueError("Prompt cannot be empty.")

    # -------------------------------------------------------
    # Workflow
    # -------------------------------------------------------

    def start(self) -> None:
        """Mark research as running."""
        self.workflow_status = WorkflowStatus.RUNNING

    def complete(self) -> None:
        """Mark research completed."""

        self.workflow_status = WorkflowStatus.COMPLETED

        self.completed_at = datetime.now(UTC)

    def fail(
        self,
        message: str,
    ) -> None:
        """Mark research failed."""

        self.workflow_status = WorkflowStatus.FAILED

        self.error_message = message

    def retry(self) -> None:
        """Retry the research."""

        self.retry_count += 1

        self.workflow_status = WorkflowStatus.QUEUED

    # -------------------------------------------------------
    # Results
    # -------------------------------------------------------

    def update_summary(
        self,
        summary: str,
    ) -> None:
        """Update AI summary."""

        self.summary = summary.strip()

    def update_response(
        self,
        response: str,
    ) -> None:
        """Store raw LLM response."""

        self.raw_response = response.strip()

    def add_citation(
        self,
        citation: str,
    ) -> None:
        """Add a citation."""

        citation = citation.strip()

        if citation:
            self.citations.append(citation)

    def update_token_usage(
        self,
        prompt_tokens: int,
        completion_tokens: int,
    ) -> None:
        """Update token statistics."""

        self.prompt_tokens = prompt_tokens

        self.completion_tokens = completion_tokens

        self.total_tokens = prompt_tokens + completion_tokens

    def update_execution_time(
        self,
        milliseconds: int,
    ) -> None:
        """Store execution duration."""

        self.execution_time_ms = milliseconds
