# Multi-Round AI Search Assistant Demo

## Project Overview
A concise demo showcasing a multi-round AI search assistant that leverages LLM function calling to intelligently determine when to perform web searches. Uses OpenRouter service with Gemini 2.5 Pro for enhanced reasoning capabilities.

## Architecture

### Core Components (3 Files)

1. **`search_assistant.py`** - Main assistant logic
   - Handles conversation flow and multi-round interactions
   - Integrates with OpenRouter API for LLM function calling
   - Manages context and conversation history
   - Determines when web search is needed via function calls

2. **`web_search.py`** - Tavily API integration
   - Implements Tavily search API functionality
   - Formats Tavily search results for LLM consumption
   - Leverages Tavily's AI-optimized search results
   - Provides clean interface for search operations

3. **`demo.py`** - Simple demo interface
   - Command-line interface for testing
   - Demonstrates multi-round conversation flow
   - Shows function calling in action
   - Provides example usage scenarios

## Technical Implementation

### Function Calling Schema
```json
{
  "name": "web_search",
  "description": "Search the web for current information when the user's query requires up-to-date data or specific facts not in training data",
  "parameters": {
    "query": "string - search query",
    "num_results": "integer - number of results (default: 5)"
  }
}
```

### Multi-Round Flow
1. User asks initial question
2. LLM analyzes if web search is needed
3. If needed, calls web_search function
4. LLM synthesizes search results with reasoning
5. User can ask follow-up questions
6. Process repeats with maintained context

### Key Features
- **Intelligent Search Triggering**: LLM decides when search is necessary
- **Context Preservation**: Maintains conversation history across rounds
- **AI-Optimized Search**: Uses Tavily's AI-focused search results
- **Result Synthesis**: Combines search results with LLM reasoning
- **Follow-up Handling**: Supports natural conversation flow

## Dependencies
- `openai` - For OpenRouter API integration
- `tavily-python` - For Tavily search API integration
- `python-dotenv` - For environment variable management

## Environment Variables
```
OPENROUTER_API_KEY=your_openrouter_key
TAVILY_API_KEY=your_tavily_api_key
```

## Usage Example
```bash
python demo.py
> What's the latest news about AI developments?
[LLM triggers web search, finds recent articles, synthesizes response]

> Can you tell me more about the specific company mentioned?
[LLM uses context, may trigger additional search if needed]
```

## Success Criteria
- Demonstrates clear function calling behavior
- Shows multi-round conversation capability
- Provides relevant and current information
- Maintains conversation context effectively
- Simple and understandable codebase (< 200 lines total)

## Tavily API Benefits
- **AI-Optimized Results**: Tavily provides search results specifically optimized for AI applications
- **Structured Data**: Returns clean, structured content perfect for LLM consumption
- **Reduced Noise**: Filters out irrelevant content and ads
- **Fast Response**: Optimized for real-time AI applications

## Future Enhancements
- Implement result caching
- Add conversation export
- Support for different LLM models
- Web interface option
- Add Tavily's advanced search features (news, academic papers, etc.)