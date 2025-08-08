#!/usr/bin/env python3
"""
Test script to demonstrate the multi-round search functionality
"""

import os
from src.search_assistant import SearchAssistant

def main():
    print("=== Testing Multi-Round Search Assistant ===\n")
    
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
        
        # Test queries that should trigger multi-round searches
        test_queries = [
            "What are the latest major developments in AI, and how are different companies responding?",
            "Tell me about recent space missions and their outcomes - I need comprehensive details",
            "What's the current state of the EV market, including recent challenges and opportunities?"
        ]
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{'='*80}")
            print(f"TEST {i}: {query}")
            print('='*80)
            
            try:
                response = assistant.chat(query)
                
                print(f"\n🤖 Final Assistant Response:")
                print("-" * 50)
                print(response)
                print("-" * 50)
                
                # Show search summary
                search_summary = assistant.get_search_summary()
                print(f"\n📊 Search Summary:")
                print(f"   Total Rounds: {search_summary['total_rounds']}")
                print(f"   Total Queries: {search_summary['total_queries']}")
                print(f"   Total Results: {search_summary['total_results']}")
                
                if search_summary['rounds_detail']:
                    print(f"   Round Details:")
                    for detail in search_summary['rounds_detail']:
                        print(f"     Round {detail['round']}: {detail['type']} - {detail['queries_count']} queries, {detail['results_count']} results")
                        if detail['reason'] != "Initial search":
                            print(f"       Reason: {detail['reason']}")
                
                # Clear history for next test
                assistant.clear_history()
                
            except Exception as e:
                print(f"❌ Error processing query '{query}': {e}")
            
            print(f"\n{'='*80}")
        
        print("\n✅ Multi-round search testing completed!")
        
    except Exception as e:
        print(f"❌ Failed to initialize assistant: {e}")

if __name__ == "__main__":
    main()
