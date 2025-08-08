#!/usr/bin/env python3
"""
Test script to demonstrate the improved multi-round search functionality
This test shows that second round searches are now more frequently triggered
"""

import os
from src.search_assistant import SearchAssistant

def main():
    print("=== Testing IMPROVED Multi-Round Search Assistant ===\n")
    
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
        
        # Test queries that should now trigger multi-round searches more frequently
        test_queries = [
            "What are the latest developments in renewable energy technology?",
            "Tell me about recent cybersecurity threats and how companies are responding",
            "What are the current trends in the cryptocurrency market and regulatory responses?",
            "What are recent advances in medical AI and their clinical applications?",
            "Give me comprehensive information about the latest space exploration missions"
        ]
        
        total_tests = len(test_queries)
        multi_round_count = 0
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{'='*80}")
            print(f"TEST {i}/{total_tests}: {query}")
            print('='*80)
            
            try:
                response = assistant.chat(query)
                
                # Show search summary
                search_summary = assistant.get_search_summary()
                rounds = search_summary['total_rounds']
                
                print(f"\n📊 Search Summary:")
                print(f"   Total Rounds: {rounds}")
                print(f"   Total Queries: {search_summary['total_queries']}")
                print(f"   Total Results: {search_summary['total_results']}")
                
                if rounds > 1:
                    multi_round_count += 1
                    print(f"   ✅ MULTI-ROUND SUCCESS! ({rounds} rounds)")
                else:
                    print(f"   ⚠️  Single round only")
                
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
            
            print(f"{'='*80}\n")
        
        # Final statistics
        success_rate = (multi_round_count / total_tests) * 100
        print(f"🎯 MULTI-ROUND SUCCESS RATE: {multi_round_count}/{total_tests} ({success_rate:.1f}%)")
        
        if success_rate >= 60:
            print("✅ EXCELLENT: Multi-round search is working well!")
        elif success_rate >= 40:
            print("⚠️  GOOD: Multi-round search is working but could be improved")
        else:
            print("❌ NEEDS IMPROVEMENT: Multi-round search is still not triggering frequently enough")
        
        print(f"\n✅ Improved multi-round search testing completed!")
        
    except Exception as e:
        print(f"❌ Failed to initialize assistant: {e}")

if __name__ == "__main__":
    main()
