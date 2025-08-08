"""User request data structure."""

from pydantic import BaseModel, validator

from src.utils.validators import validate_user_request


class UserRequest(BaseModel):
    """Data model for user request."""
    query: str

    # Validate and clean input query
    _validate_query = validator('query', allow_reuse=True, pre=True)(validate_user_request)
