from __future__ import annotations

import pytest

from tests.builders.article_builder import ArticleBuilder


@pytest.fixture
def article_builder() -> ArticleBuilder:
    return ArticleBuilder()
