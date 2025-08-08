"""Search result data structures."""

from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, validator

from config.config import Config


class SearchResult(BaseModel):
    """Data model for individual search result."""
    title: str
    url: str
    content: str
    score: Optional[float] = None
    published_date: Optional[str] = None
    
    @validator('url')
    def validate_url(cls, v):
        """Basic URL validation."""
        if not v.startswith(('http://', 'https://')):
            raise ValueError('URL must start with http:// or https://')
        return v


class SearchRoundResult(BaseModel):
    """Data model for search results from a single round."""
    round_number: int
    keywords: List[str]
    timestamp: datetime
    results: List[SearchResult]
    metadata: Optional[Dict[str, Any]] = {}
    
    @validator('round_number')
    def validate_round_number(cls, v):
        """Validate round number is positive."""
        if v < 1:
            raise ValueError('Round number must be positive')
        return v
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for storage."""
        return {
            'round': self.round_number,
            'keywords': self.keywords,
            'timestamp': self.timestamp.isoformat(),
            'results': [result.dict() for result in self.results],
            'metadata': self.metadata
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SearchRoundResult':
        """Create from dictionary."""
        results = [SearchResult(**result) for result in data['results']]
        return cls(
            round_number=data['round'],
            keywords=data['keywords'],
            timestamp=datetime.fromisoformat(data['timestamp']),
            results=results,
            metadata=data.get('metadata', {})
        )
    
    def get_content_summary(self, max_length: int = None) -> str:
        """Get a summary of all search result content."""
        if max_length is None:
            max_length = Config.MAX_SUMMARY_LENGTH
            
        summary_parts = []
        current_length = 0
        
        for i, result in enumerate(self.results):
            # Use configurable content limit per result
            content_limit = Config.MAX_CONTENT_PER_RESULT
            content_preview = result.content[:content_limit] if len(result.content) > content_limit else result.content
            content_suffix = "..." if len(result.content) > content_limit else ""
            
            result_summary = f"Result {i+1}: {result.title}\nURL: {result.url}\nContent: {content_preview}{content_suffix}\n\n"
            
            if current_length + len(result_summary) > max_length:
                break
            
            summary_parts.append(result_summary)
            current_length += len(result_summary)
        
        return ''.join(summary_parts)
