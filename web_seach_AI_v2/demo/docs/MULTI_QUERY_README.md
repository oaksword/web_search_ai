# Multi-Query Search Feature

## Overview

This AI Search Assistant now supports **multi-query search**, allowing the AI to perform multiple related searches simultaneously for comprehensive coverage of topics. Instead of searching with just one keyword/query, the assistant intelligently generates multiple related queries to gather more complete information.

## Key Improvements

### 1. Enhanced Function Schema
- **Before**: Single `query` parameter (string)
- **After**: `queries` parameter (array of strings, 1-5 items)
- **Additional**: `num_results_per_query` parameter for controlling results per query

### 2. Intelligent Query Generation
The AI now automatically generates multiple related queries for topics like:
- **AI developments** → `["latest AI news 2024", "artificial intelligence breakthroughs", "AI industry updates", "machine learning developments"]`
- **Space exploration** → `["recent space missions", "NASA latest updates", "SpaceX developments", "space technology breakthroughs"]`
- **Electric vehicles** → `["EV market trends 2024", "electric vehicle sales", "Tesla news", "EV technology advances"]`

### 3. Improved Result Formatting
- Organized results by query
- Clear section headers for each search
- Consolidated summary with total result count
- Better error handling for failed queries

## Technical Implementation

### Function Schema Changes
```json
{
  "name": "web_search",
  "parameters": {
    "queries": {
      "type": "array",
      "items": {"type": "string"},
      "description": "Array of search queries for comprehensive coverage",
      "minItems": 1,
      "maxItems": 5
    },
    "num_results_per_query": {
      "type": "integer", 
      "default": 3,
      "description": "Results to return per query"
    }
  }
}
```

### New Methods
- `format_multiple_results_for_llm()`: Formats results from multiple queries
- Updated `_execute_function_call()`: Handles array of queries

### Enhanced System Prompt
The system prompt now includes examples and strategies for effective multi-query usage, encouraging the LLM to:
- Break complex topics into specific aspects
- Use different phrasings and keywords
- Include variations and different perspectives
- Search for both broad and specific terms

## Benefits

1. **Comprehensive Coverage**: Multiple perspectives on the same topic
2. **Reduced Bias**: Different query phrasings capture diverse results
3. **Better Accuracy**: More data points lead to more reliable information
4. **Efficiency**: Single function call executes multiple searches
5. **Scalability**: Easy to adjust number of queries and results

## Usage Examples

### Before (Single Query)
```
User: "Tell me about recent AI developments"
Search: "recent AI developments"
Results: 5 results from one query
```

### After (Multi-Query)
```
User: "Tell me about recent AI developments"
Searches: 
  - "latest AI news 2024"
  - "artificial intelligence breakthroughs" 
  - "AI industry updates"
  - "machine learning developments"
Results: 12 results (3 per query) with comprehensive coverage
```

## Testing

Run the test script to see the multi-query feature in action:

```bash
python test_multi_query.py
```

Or use the interactive demo:

```bash
python demo.py
```

## Configuration

The multi-query feature works with the existing environment variables:
- `OPENROUTER_API_KEY`: For the LLM API access
- `TAVILY_API_KEY`: For web search functionality

## Next Steps

This addresses the first issue (single keyword limitation). The second issue (multiple search rounds) could be tackled by implementing:
1. Iterative search based on initial results
2. Follow-up questions generation
3. Adaptive query refinement
4. Search depth control parameters

The multi-query approach provides a solid foundation for these future enhancements.
