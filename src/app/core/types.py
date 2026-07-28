"""
types.py
========

Common type aliases used throughout the AI Editorial Platform.

Purpose
-------
Provides reusable semantic type aliases that improve readability,
maintainability, and type safety across the application.

Guidelines
----------
- Only reusable aliases belong here.
- Business models should live in the domain layer.
- Keep this module dependency-free.
"""

from __future__ import annotations

from typing import Any, NewType

# ---------------------------------------------------------------------
# Generic Dictionaries
# ---------------------------------------------------------------------

type JSONDict = dict[str, Any]
type JSONList = list[JSONDict]

type ConfigDict = dict[str, Any]
type Metadata = dict[str, Any]
type Headers = dict[str, str]
type QueryParams = dict[str, str]

# ---------------------------------------------------------------------
# Content
# ---------------------------------------------------------------------

ArticleId = NewType("ArticleId", str)

type ArticleTitle = str
type ArticleBody = str
type ArticleSummary = str

type TopicName = str
type Keyword = str
type LanguageCode = str

# ---------------------------------------------------------------------
# URLs
# ---------------------------------------------------------------------

type URL = str
type RSSFeedURL = str
type ImageURL = str

# ---------------------------------------------------------------------
# AI
# ---------------------------------------------------------------------

type Prompt = str
type PromptVariables = dict[str, Any]

type LLMResponse = str
type EmbeddingVector = list[float]

# ---------------------------------------------------------------------
# WordPress
# ---------------------------------------------------------------------

WordPressPostId = NewType("WordPressPostId", int)

# ---------------------------------------------------------------------
# Time
# ---------------------------------------------------------------------

type Timestamp = str

# ---------------------------------------------------------------------
# Identifiers
# ---------------------------------------------------------------------

WorkflowId = NewType("WorkflowId", str)
CorrelationId = NewType("CorrelationId", str)
RequestId = NewType("RequestId", str)
SessionId = NewType("SessionId", str)
