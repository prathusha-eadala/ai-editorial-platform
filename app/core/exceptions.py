"""
Application-specific exception hierarchy.
"""


class AIEditorialPlatformError(Exception):
    """Base exception for all application-specific errors."""


class ConfigurationError(AIEditorialPlatformError):
    """Raised when application configuration is invalid."""


class ValidationError(AIEditorialPlatformError):
    """Raised when configuration validation fails."""


class NewsDiscoveryError(AIEditorialPlatformError):
    """Raised when news discovery fails."""


class ContentExtractionError(AIEditorialPlatformError):
    """Raised when article extraction fails."""


class ResearchError(AIEditorialPlatformError):
    """Raised when AI research fails."""


class EditorialGenerationError(AIEditorialPlatformError):
    """Raised when editorial generation fails."""


class SEOOptimizationError(AIEditorialPlatformError):
    """Raised when SEO optimization fails."""


class PublishingError(AIEditorialPlatformError):
    """Raised when publishing fails."""
