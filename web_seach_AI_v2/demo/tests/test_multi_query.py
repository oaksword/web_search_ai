#!/usr/bin/env python3
"""
Test script to demonstrate the multi-query search functionality
"""

import os
from src.search_assistant import SearchAssistant

def main():
    print("=== Testing Multi-Query Search Assistant ===\n")
    
    # Check if environment variables are set
    if not os.getenv("OPENROUTER_API_KEY"):
        print("❌ OPENROUTER_API_KEY not found in environment")
        return
    
    if not os.getenv("TAVILY_API_KEY"):
        print("❌ TAVILY_API_KEY not found in environment") 
        return
    
    try:
        # Initialize the assistant
        assistant = SearchAssistant()
        
        # Test queries that should trigger multi-query searches
        test_queries = [
            "What are the latest developments in AI?",
            "Tell me about recent space exploration news",
            "What's happening with electric vehicles lately?"
        ]
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{'='*60}")
            print(f"TEST {i}: {query}")
            print('='*60)
            
            try:
                response = assistant.chat(query)
                print(f"\n🤖 Assistant Response:")
                print(response)
                
                # Clear history for next test
                assistant.clear_history()
                
            except Exception as e:
                print(f"❌ Error processing query '{query}': {e}")
            
            print(f"\n{'='*60}")
        
        print("\n✅ Multi-query testing completed!")
        
    except Exception as e:
        print(f"❌ Failed to initialize assistant: {e}")

if __name__ == "__main__":
    main()
