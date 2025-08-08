"""Utilities module for Web Search AI."""

from .exceptions import (
    WebSearchAIError,
    APIError,
    ConfigurationError,
    ValidationError,
    StorageError
)
from .logger import get_logger
from .validators import validate_keywords, validate_search_results

__all__ = [
    "WebSearchAIError",
    "APIError", 
    "ConfigurationError",
    "ValidationError",
    "StorageError",
    "get_logger",
    "validate_keywords",
    "validate_search_results"
]
