#!/usr/bin/env python3

import os
from dotenv import load_dotenv
from src.web_search import WebSearcher

def test_search():
    load_dotenv()
    
    print("🧪 Testing Tavily API integration...")
    print("=" * 50)
    
    # Check if API key is set
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        print("❌ TAVILY_API_KEY not found in environment variables")
        print("Please set your Tavily API key in .env file")
        return
    
    print(f"✅ API Key found: {api_key[:10]}...")
    
    try:
        searcher = WebSearcher()
        print("✅ WebSearcher initialized successfully")
        
        # Test search
        test_query = "latest AI news 2024"
        print(f"\n🔍 Testing search with query: '{test_query}'")
        
        results = searcher.search(test_query, num_results=3)
        
        print(f"\n📊 Search completed!")
        print(f"Query: {results.get('query')}")
        print(f"Total results: {results.get('total_results', 0)}")
        
        if "error" in results:
            print(f"❌ Error: {results['error']}")
        else:
            print(f"✅ Search successful!")
            if results.get('answer'):
                print(f"AI Answer: {results['answer'][:100]}...")
            
            for i, result in enumerate(results.get('results', []), 1):
                print(f"\n{i}. {result.get('title', 'No title')}")
                print(f"   URL: {result.get('url', 'No URL')}")
                print(f"   Content preview: {result.get('content', 'No content')[:100]}...")
        
        print(f"\n📤 Formatted output:")
        formatted = searcher.format_results_for_llm(results)
        
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")

if __name__ == "__main__":
    test_search()