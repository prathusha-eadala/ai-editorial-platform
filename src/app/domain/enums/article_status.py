from enum import StrEnum


class ArticleStatus(StrEnum):
    DISCOVERED = "discovered"
    RESEARCHING = "researching"
    DRAFT = "draft"
    REVIEW = "review"
    APPROVED = "approved"
    PUBLISHED = "published"
    FAILED = "failed"
    ARCHIVED = "archived"


__all__ = ["ArticleStatus"]
