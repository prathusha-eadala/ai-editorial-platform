from enum import StrEnum


class ContentType(StrEnum):
    NEWS = "news"
    BLOG = "blog"
    ANALYSIS = "analysis"
    TUTORIAL = "tutorial"
    OPINION = "opinion"
    SUMMARY = "summary"


__all__ = ["ContentType"]
