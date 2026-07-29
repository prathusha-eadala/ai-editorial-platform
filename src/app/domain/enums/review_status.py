from enum import StrEnum


class ReviewStatus(StrEnum):
    PENDING = "pending"
    UNDER_REVIEW = "under_review"
    APPROVED = "approved"
    REJECTED = "rejected"


__all__ = ["ReviewStatus"]
