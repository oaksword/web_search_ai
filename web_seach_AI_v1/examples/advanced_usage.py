"""Advanced usage example for Web Search AI."""

import sys
import os
import json
from datetime import datetime

# Add src directory to Python path  
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from config.config import Config
from src.core.search_engine import MultiRoundSearchEngine
from src.core.storage import SearchResultStorage
from src.models.response import FinalResponse
from src.utils.logger import get_logger


def analyze_search_results(final_response: FinalResponse):
    """Analyze and display detailed search results."""
    
    print(f"\n{'='*80}")
    print("DETAILED SEARCH ANALYSIS")
    print('='*80)
    
    print(f"Query: {final_response.user_query}")
    print(f"Timestamp: {final_response.timestamp}")
    print(f"Total search rounds: {len(final_response.search_rounds)}")
    print(f"Total results: {final_response.get_total_results_count()}")
    
    # Analyze each round
    for i, round_result in enumerate(final_response.search_rounds, 1):
        print(f"\n--- Round {i} ---")
        print(f"Keywords: {', '.join(round_result.keywords)}")
        print(f"Results count: {len(round_result.results)}")
        print(f"Timestamp: {round_result.timestamp}")
        
        # Show top 3 results from this round
        for j, result in enumerate(round_result.results[:3], 1):
            print(f"  {j}. {result.title}")
            print(f"     URL: {result.url}")
            print(f"     Content: {result.content[:100]}...")
    
    print(f"\n--- Final Response ---")
    print(final_response.response_text)
    
    print(f"\n--- Sources ({len(final_response.get_sources())}) ---")
    for i, source in enumerate(final_response.get_sources(), 1):
        print(f"{i}. {source}")


def main():
    """Advanced usage example with detailed analysis."""
    
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"Configuration error: {e}")
        print("Please set up your API keys in .env file")
        return
    
    # Initialize components
    logger = get_logger()
    storage = SearchResultStorage()
    search_engine = MultiRoundSearchEngine(storage=storage)
    
    # Complex query requiring multiple search rounds
    query = "Impact of artificial intelligence on job market and employment trends in 2024"
    
    print(f"Processing complex query: {query}")
    
    try:
        # Get detailed response
        final_response = search_engine.process_request(query)
        
        # Analyze results
        analyze_search_results(final_response)
        
        # Save full response to file
        response_dict = final_response.to_dict()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"detailed_analysis_{timestamp}.json"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(response_dict, f, indent=2, ensure_ascii=False)
        
        print(f"\nDetailed analysis saved to: {output_file}")
        
        # Show recent files in cache
        recent_files = storage.get_recent_files(5)
        print(f"\nRecent cache files ({len(recent_files)}):")
        for file_path in recent_files:
            print(f"  - {file_path.name}")
        
    except Exception as e:
        logger.error(f"Error in advanced usage: {str(e)}")
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
