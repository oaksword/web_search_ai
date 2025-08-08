"""Input/output validation functions."""

import re
from typing import List, Dict, Any

from .exceptions import ValidationError


def validate_keywords(keywords: str) -> List[str]:
    """Validate and parse comma-separated keywords."""
    if not keywords or not keywords.strip():
        raise ValidationError("Keywords cannot be empty")
    
    # Split by comma and clean up
    keyword_list = [kw.strip() for kw in keywords.split(',')]
    
    # Remove empty keywords
    keyword_list = [kw for kw in keyword_list if kw]
    
    if not keyword_list:
        raise ValidationError("No valid keywords found after parsing")
    
    # Basic validation - ensure keywords are reasonable
    for keyword in keyword_list:
        if len(keyword) > 100:
            raise ValidationError(f"Keyword too long: {keyword}")
        if len(keyword) < 2:
            raise ValidationError(f"Keyword too short: {keyword}")
    
    return keyword_list


def validate_search_results(results: Dict[str, Any]) -> None:
    """Validate search results structure."""
    if not isinstance(results, dict):
        raise ValidationError("Search results must be a dictionary")
    
    required_fields = ['round', 'results']
    for field in required_fields:
        if field not in results:
            raise ValidationError(f"Missing required field: {field}")
    
    if not isinstance(results['round'], int) or results['round'] < 1:
        raise ValidationError("Round must be a positive integer")
    
    if not isinstance(results['results'], list):
        raise ValidationError("Results must be a list")


def validate_user_request(request: str) -> str:
    """Validate and clean user request."""
    if not request or not request.strip():
        raise ValidationError("User request cannot be empty")
    
    cleaned_request = request.strip()
    
    if len(cleaned_request) < 5:
        raise ValidationError("User request is too short to be meaningful")
    
    if len(cleaned_request) > 2000:
        raise ValidationError("User request is too long (max 2000 characters)")
    
    return cleaned_request


def validate_api_response(response_data: Dict[str, Any], required_fields: List[str]) -> None:
    """Validate API response structure."""
    if not isinstance(response_data, dict):
        raise ValidationError("API response must be a dictionary")
    
    for field in required_fields:
        if field not in response_data:
            raise ValidationError(f"Missing required field in API response: {field}")


def sanitize_filename(filename: str) -> str:
    """Sanitize filename for safe file system operations."""
    # Remove or replace invalid characters
    sanitized = re.sub(r'[<>:"/\\|?*]', '_', filename)
    
    # Remove leading/trailing spaces and dots
    sanitized = sanitized.strip(' .')
    
    # Ensure it's not empty
    if not sanitized:
        sanitized = "untitled"
    
    # Limit length
    if len(sanitized) > 200:
        sanitized = sanitized[:200]
    
    return sanitized
