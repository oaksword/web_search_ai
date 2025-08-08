"""Main orchestration script for Web Search AI."""

import sys

from src.core.search_engine import MultiRoundSearchEngine
from src.utils.logger import get_logger
from src.utils.validators import validate_user_request


def main(query: str) -> None:
    """Main function to execute multi-round search for a given query."""
    
    # Initialize logger
    logger = get_logger()
    logger.info("Starting Web Search AI")
    
    # Validate and clean input query
    try:
        cleaned_query = validate_user_request(query)
    except ValueError as e:
        logger.error(f"Invalid user request: {str(e)}")
        return
    
    # Initialize search engine
    search_engine = MultiRoundSearchEngine()
    
    # Handle request
    response = search_engine.handle_request(cleaned_query)
    print(response)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <query>")
        sys.exit(1)
    
    main(sys.argv[1])
