"""Basic usage example for Web Search AI."""

import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from config.config import Config
from src.core.search_engine import MultiRoundSearchEngine
from src.utils.logger import get_logger


def main():
    """Basic usage example."""
    
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"Configuration error: {e}")
        print("Please set up your API keys in .env file")
        return
    
    # Initialize logger
    logger = get_logger()
    
    # Example queries
    queries = [
        "Latest news on AI advancements",
        "Climate change impacts on polar bears",
        "Best practices for Python web development 2024"
    ]
    
    # Initialize search engine
    search_engine = MultiRoundSearchEngine()
    
    for query in queries:
        print(f"\n{'='*60}")
        print(f"Processing query: {query}")
        print('='*60)
        
        try:
            response = search_engine.handle_request(query)
            print(response)
        except Exception as e:
            logger.error(f"Error processing query '{query}': {str(e)}")
            print(f"Error: {e}")
        
        print("\n" + "-"*60)


if __name__ == "__main__":
    main()
