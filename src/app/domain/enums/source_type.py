from enum import StrEnum


class SourceType(StrEnum):
    RSS = "rss"
    WEBSITE = "website"
    NEWS_API = "news_api"
    MANUAL = "manual"
    SOCIAL_MEDIA = "social_media"


__all__ = ["SourceType"]
