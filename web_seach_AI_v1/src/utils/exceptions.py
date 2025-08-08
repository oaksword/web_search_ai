"""Custom exception classes for Web Search AI."""


class WebSearchAIError(Exception):
    """Base exception class for Web Search AI."""
    pass


class APIError(WebSearchAIError):
    """Exception raised for API-related errors."""
    
    def __init__(self, message: str, status_code: int = None, response_text: str = None):
        super().__init__(message)
        self.status_code = status_code
        self.response_text = response_text


class ConfigurationError(WebSearchAIError):
    """Exception raised for configuration-related errors."""
    pass


class ValidationError(WebSearchAIError):
    """Exception raised for validation errors."""
    pass


class StorageError(WebSearchAIError):
    """Exception raised for storage-related errors."""
    pass


class RetryExhaustedError(WebSearchAIError):
    """Exception raised when all retry attempts are exhausted."""
    pass
