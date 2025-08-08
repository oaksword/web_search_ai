"""Final response data structure."""

from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel

from .search_result import SearchRoundResult


class FinalResponse(BaseModel):
    """Data model for final response."""
    user_query: str
    response_text: str
    search_rounds: List[SearchRoundResult]
    timestamp: datetime
    metadata: Optional[Dict[str, Any]] = {}
    
    def get_sources(self) -> List[str]:
        """Extract unique source URLs from all search rounds."""
        sources = set()
        for round_result in self.search_rounds:
            for result in round_result.results:
                sources.add(result.url)
        return list(sources)
    
    def get_total_results_count(self) -> int:
        """Get total number of search results across all rounds."""
        return sum(len(round_result.results) for round_result in self.search_rounds)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for storage."""
        return {
            'user_query': self.user_query,
            'response_text': self.response_text,
            'search_rounds': [round_result.to_dict() for round_result in self.search_rounds],
            'timestamp': self.timestamp.isoformat(),
            'metadata': self.metadata
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'FinalResponse':
        """Create from dictionary."""
        search_rounds = [SearchRoundResult.from_dict(round_data) for round_data in data['search_rounds']]
        return cls(
            user_query=data['user_query'],
            response_text=data['response_text'],
            search_rounds=search_rounds,
            timestamp=datetime.fromisoformat(data['timestamp']),
            metadata=data.get('metadata', {})
        )
