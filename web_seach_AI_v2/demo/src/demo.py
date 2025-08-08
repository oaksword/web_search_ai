#!/usr/bin/env python3

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
from search_assistant import SearchAssistant

def print_banner():
    print("=" * 60)
    print("🔍 Multi-Round AI Search Assistant Demo")
    print("=" * 60)
    print("This demo showcases an AI assistant with advanced multi-round search capabilities.")
    print("The AI will automatically perform multiple search rounds with follow-up queries")
    print("to gather the most comprehensive and accurate information available.")
    print("\nCommands:")
    print("  - Type your questions naturally")
    print("  - 'history' - Show conversation history")
    print("  - 'search_summary' - Show search round details")
    print("  - 'clear' - Clear conversation history")
    print("  - 'quit' or 'exit' - Exit the demo")
    print("=" * 60)
    print()

def print_search_info(assistant):
    search_info = assistant.get_last_search_info()
    if search_info:
        print(f"\n🔍 [Web Search Performed]")
        print(f"📝 [Results retrieved successfully]")
        print()

def show_history(assistant):
    history = assistant.get_conversation_history()
    if not history:
        print("No conversation history yet.")
        return
    
    print("\n" + "=" * 40)
    print("📚 CONVERSATION HISTORY")
    print("=" * 40)
    
    for i, msg in enumerate(history, 1):
        role = msg["role"].upper()
        content = msg["content"]
        
        if role == "USER":
            print(f"\n{i}. 👤 USER:")
            print(f"   {content}")
        elif role == "ASSISTANT":
            print(f"\n{i}. 🤖 ASSISTANT:")
            print(f"   {content}")
            
            if msg.get("function_call"):
                fc = msg["function_call"]
                print(f"   🔍 [Called: {fc.get('name')} with {fc.get('arguments')}]")
    
    print("\n" + "=" * 40)

def show_search_summary(assistant):
    search_summary = assistant.get_search_summary()
    
    if search_summary["total_rounds"] == 0:
        print("No search activity in current conversation.")
        return
    
    print("\n" + "=" * 50)
    print("📈 SEARCH ACTIVITY SUMMARY")
    print("=" * 50)
    print(f"Total Search Rounds: {search_summary['total_rounds']}")
    print(f"Total Queries Executed: {search_summary['total_queries']}")
    print(f"Total Results Retrieved: {search_summary['total_results']}")
    
    if search_summary['rounds_detail']:
        print("\nRound-by-Round Details:")
        for detail in search_summary['rounds_detail']:
            round_type = "Initial Search" if detail['type'] == 'web_search' else "Follow-up Search"
            print(f"  Round {detail['round']}: {round_type}")
            print(f"    Queries: {detail['queries_count']}")
            print(f"    Results: {detail['results_count']}")
            if detail['reason'] != "Initial search":
                print(f"    Reason: {detail['reason']}")
            print()
    
    print("=" * 50)

def main():
    try:
        assistant = SearchAssistant()
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        print("\nPlease ensure you have set up your environment variables:")
        print("- OPENROUTER_API_KEY")
        print("- TAVILY_API_KEY")
        print("\nYou can create a .env file with these variables.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Initialization Error: {e}")
        sys.exit(1)
    
    print_banner()
    
    print("🚀 Assistant initialized successfully!")
    print("💡 Try asking about recent events, current news, or specific facts.")
    print("\n🔥 The assistant will use multiple related search queries for comprehensive coverage!")
    print("\nExample questions:")
    print("  - What are the latest developments in AI? (searches multiple AI aspects)")
    print("  - Tell me about recent space exploration news (covers different space agencies)")
    print("  - What's happening with electric vehicles lately? (various EV topics)")
    print("  - Current trends in renewable energy (multiple energy sources)")
    print()
    
    while True:
        try:
            user_input = input("👤 You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Thanks for using the AI Search Assistant!")
                break
            
            elif user_input.lower() == 'history':
                show_history(assistant)
                continue
            
            elif user_input.lower() == 'clear':
                assistant.clear_history()
                print("🧹 Conversation history cleared.")
                continue
            
            elif user_input.lower() == 'search_summary':
                show_search_summary(assistant)
                continue
            
            elif user_input.lower() == 'help':
                print_banner()
                continue
            
            print("\n🤖 Assistant: ", end="", flush=True)
            
            response = assistant.chat(user_input)
            print(response)
            
            print_search_info(assistant)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again or type 'quit' to exit.")

if __name__ == "__main__":
    main()