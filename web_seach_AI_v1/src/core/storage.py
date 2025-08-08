"""Storage management for search results."""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional

from config.config import Config
from src.models.search_result import SearchRoundResult
from src.utils.exceptions import StorageError
from src.utils.logger import get_logger
from src.utils.validators import sanitize_filename


class SearchResultStorage:
    """Class for managing storage of search results."""
    
    def __init__(self, cache_dir: Optional[Path] = None):
        self.cache_dir = cache_dir or Config.SEARCH_CACHE_DIR
        self.logger = get_logger(__name__)
        
        # Ensure cache directory exists
        self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def save_search_round(self, user_query: str, search_round: SearchRoundResult) -> Path:
        """Save search round results to file."""
        try:
            # Create filename based on query and round
            sanitized_query = sanitize_filename(user_query)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{sanitized_query}_round{search_round.round_number}_{timestamp}.json"
            
            file_path = self.cache_dir / filename
            
            # Convert to dictionary and save
            data = search_round.to_dict()
            data['user_query'] = user_query  # Include original query for reference
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            self.logger.info(f"Search round {search_round.round_number} saved to {file_path}")
            return file_path
            
        except Exception as e:
            error_msg = f"Failed to save search round: {str(e)}"
            self.logger.error(error_msg)
            raise StorageError(error_msg)
    
    def load_search_round(self, file_path: Path) -> SearchRoundResult:
        """Load search round results from file."""
        try:
            if not file_path.exists():
                raise StorageError(f"Search round file not found: {file_path}")
            
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Remove user_query if present (not part of SearchRoundResult)
            data.pop('user_query', None)
            
            search_round = SearchRoundResult.from_dict(data)
            self.logger.info(f"Search round loaded from {file_path}")
            return search_round
            
        except Exception as e:
            error_msg = f"Failed to load search round: {str(e)}"
            self.logger.error(error_msg)
            raise StorageError(error_msg)
    
    def save_combined_results(self, user_query: str, search_rounds: List[SearchRoundResult]) -> Path:
        """Save combined results from all search rounds."""
        try:
            sanitized_query = sanitize_filename(user_query)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{sanitized_query}_combined_{timestamp}.json"
            
            file_path = self.cache_dir / filename
            
            data = {
                'user_query': user_query,
                'timestamp': datetime.now().isoformat(), 
                'total_rounds': len(search_rounds),
                'search_rounds': [round_result.to_dict() for round_result in search_rounds]
            }
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            self.logger.info(f"Combined results from {len(search_rounds)} rounds saved to {file_path}")
            return file_path
            
        except Exception as e:
            error_msg = f"Failed to save combined results: {str(e)}"
            self.logger.error(error_msg)
            raise StorageError(error_msg)
    
    def get_recent_files(self, limit: int = 10) -> List[Path]:
        """Get list of most recent search result files."""
        try:
            json_files = list(self.cache_dir.glob("*.json"))
            json_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
            return json_files[:limit]
            
        except Exception as e:
            error_msg = f"Failed to get recent files: {str(e)}"
            self.logger.error(error_msg)
            raise StorageError(error_msg)
    
    def cleanup_old_files(self, days_to_keep: int = 7) -> int:
        """Clean up old search result files."""
        try:
            cutoff_time = datetime.now().timestamp() - (days_to_keep * 24 * 60 * 60)
            deleted_count = 0
            
            for file_path in self.cache_dir.glob("*.json"):
                if file_path.stat().st_mtime < cutoff_time:
                    file_path.unlink()
                    deleted_count += 1
            
            self.logger.info(f"Cleaned up {deleted_count} old search result files")
            return deleted_count
            
        except Exception as e:
            error_msg = f"Failed to cleanup old files: {str(e)}"
            self.logger.error(error_msg)
            raise StorageError(error_msg)
