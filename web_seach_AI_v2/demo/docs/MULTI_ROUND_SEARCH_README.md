# Multi-Round Search Feature

## Overview

The AI Search Assistant now supports **multi-round search capabilities**, allowing the AI to perform iterative searches with follow-up queries based on initial results. The LLM can intelligently decide when to perform additional searches and what specific information to look for, with a configurable maximum number of search rounds to prevent infinite loops.

## Key Features

### 1. Intelligent Search Rounds
- **Adaptive Decision Making**: The LLM determines when follow-up searches are needed
- **Contextual Follow-ups**: Each round builds upon previous search results
- **Configurable Limits**: Maximum 3 search rounds per conversation turn (adjustable)
- **Search Context Tracking**: Complete history of all search rounds for the conversation

### 2. Two Search Function Types

#### Initial Search (`web_search`)
- Multiple related queries (1-5 per call)
- Comprehensive initial coverage of the topic
- 3 results per query by default

#### Follow-up Search (`search_followup`)
- Targeted follow-up queries (1-3 per call)
- Must provide a reason for the follow-up
- 2 results per query by default (focused searching)

### 3. Multi-Round Logic Flow
```
User Query → Round 1: web_search → Analyze Results → 
  ↓ (if gaps/conflicts found)
Round 2: search_followup → Analyze Results →
  ↓ (if still needed and under limit)  
Round 3: search_followup → Final Response
```

## Technical Implementation

### Function Schema Updates

#### web_search Function (unchanged from multi-query)
```json
{
  "name": "web_search",
  "parameters": {
    "queries": ["array of 1-5 search strings"],
    "num_results_per_query": "integer (default: 3)"
  }
}
```

#### NEW: search_followup Function
```json
{
  "name": "search_followup", 
  "parameters": {
    "followup_queries": ["array of 1-3 specific follow-up strings"],
    "reason": "string explaining why follow-up is needed",
    "num_results_per_query": "integer (default: 2)"
  }
}
```

### Enhanced Chat Method
The `chat()` method now implements a **multi-round loop**:

1. **Reset Context**: Clear search rounds for new conversation turn
2. **Search Loop**: Continue until max rounds reached or follow-up completed
3. **LLM Decides**: Each round, LLM chooses whether to search or respond
4. **Context Building**: Each search adds to the conversation context
5. **Final Response**: Generate comprehensive response using all search data

### Search Context Management
```python
# Track search activity
self.search_context: List[Dict[str, Any]] = []

# Each search round stores:
{
    "round": 1,
    "function": "web_search" | "search_followup", 
    "queries": ["query1", "query2"],
    "reason": "Why this search was needed" (for follow-ups),
    "results_count": 15,
    "timestamp": "now"
}
```

### New Utility Methods
- `get_search_context()`: Get full search history for current turn
- `get_search_summary()`: Get summary statistics and round details
- `clear_history()`: Now also resets search context

## Enhanced System Prompt

The system prompt now includes **multi-round strategy guidance**:

```
MULTI-ROUND SEARCH STRATEGY: You have access to follow-up searches when initial results need clarification or deeper investigation:
1. Start with web_search for initial broad coverage
2. Analyze the results for gaps, inconsistencies, or areas needing more detail  
3. Use search_followup for specific clarifications or deeper investigation
4. Maximum 3 search rounds total per conversation

Use search_followup when:
- Initial results have conflicting information that needs clarification
- You need more recent or specific data on a particular aspect
- Results mention something important but lack sufficient detail
- You need to verify or cross-reference important claims
- The initial search missed key aspects of the topic
```

## Result Formatting

### Multi-Query Results (existing)
```
=== MULTI-QUERY SEARCH RESULTS ===
--- QUERY 1: latest AI news 2024 ---
AI Summary: ...
Found 3 results:
1. Title...
   URL: ...
   Content: ...
--- QUERY 2: AI industry updates ---
...
=== TOTAL: 15 results across 5 queries ===
```

### NEW: Follow-up Results
```
=== FOLLOW-UP SEARCH RESULTS (Round 2) ===
Reason for follow-up: Need more specific data on GPT-4 performance metrics

--- FOLLOW-UP QUERY 1: GPT-4 benchmark results 2024 ---
AI Summary: ...
Found 2 additional results:
F1. Title...
    URL: ...
    Content: ...

=== FOLLOW-UP TOTAL: 4 additional results across 2 follow-up queries ===
```

## Usage Examples

### Example 1: Basic Multi-Round Search
```
User: "What are the latest developments in AI?"

Round 1: web_search
- Queries: ["latest AI news 2024", "AI breakthroughs", "artificial intelligence updates"]
- Results: 9 results covering general AI news

LLM Analysis: "The results mention GPT-4 improvements but lack specific performance data"

Round 2: search_followup  
- Queries: ["GPT-4 performance benchmarks", "GPT-4 vs GPT-3.5 comparison"]
- Reason: "Need specific performance metrics mentioned in initial results"
- Results: 4 additional targeted results

Final Response: Comprehensive answer combining all 13 results
```

### Example 2: Conflict Resolution
```
User: "What's the current status of the Mars rover missions?"

Round 1: web_search
- Queries: ["Mars rover status 2024", "Perseverance rover updates", "NASA Mars mission"]
- Results: 12 results with some conflicting status information

Round 2: search_followup
- Queries: ["Mars rover operational status January 2025"]  
- Reason: "Clarify conflicting information about rover operational status"
- Results: 2 recent clarifying results

Final Response: Accurate status with conflicts resolved
```

## Configuration Options

### Adjustable Parameters
```python
# In SearchAssistant.__init__()
self.max_search_rounds = 3  # Maximum rounds per conversation
```

### Search Result Limits
```python
# web_search defaults
"num_results_per_query": 3
"maxItems": 5  # max queries per round

# search_followup defaults  
"num_results_per_query": 2
"maxItems": 3  # max follow-up queries per round
```

## Demo Enhancements

### New Commands
- `search_summary`: Show detailed search round statistics
- Enhanced logging with round numbers and search reasoning

### Example Demo Session
```
👤 You: What are the latest developments in AI?

🤖 [Round 1] Sending request to google/gemini-2.5-pro...
📝 Response received. Tool calls: True
🔧 Tool call detected: web_search
🔍 [Round 1] Executing web search with 4 queries: latest AI news 2024, AI breakthroughs, artificial intelligence updates, machine learning developments
...

🤖 [Round 2] Sending request to google/gemini-2.5-pro...  
📝 Response received. Tool calls: True
🔧 Tool call detected: search_followup
🔎 [Round 2] Follow-up search: Need specific details on GPT-4 performance metrics mentioned in initial results
    Queries: GPT-4 benchmark scores, GPT-4 performance analysis
...

🔄 Generating final response with 2 search rounds...
📈 Search Summary: 2 rounds completed
   Round 1: web_search - 12 results
   Round 2: search_followup - 4 results

🤖 Assistant: [Comprehensive response using all 16 results]
```

## Benefits Achieved

✅ **Adaptive Intelligence**: LLM decides when more information is needed  
✅ **Iterative Refinement**: Each round improves information quality  
✅ **Conflict Resolution**: Follow-ups can clarify contradictory information  
✅ **Comprehensive Coverage**: Combines broad initial search with targeted follow-ups  
✅ **Controlled Exploration**: Maximum round limits prevent infinite searches  
✅ **Contextual Awareness**: Each round builds on previous search results  
✅ **Transparent Process**: Clear logging and summaries of search activity  

## Testing

### Basic Functionality Test
```bash
python -c "from search_assistant import SearchAssistant; print('✅ Multi-round feature loaded')"
```

### Interactive Demo
```bash  
python demo.py
# Try: "What are the latest developments in AI, and how are different companies responding?"
```

### Comprehensive Test Suite
```bash
python test_multiround_search.py
```

## Future Enhancements

The multi-round architecture provides foundation for:
1. **Dynamic Round Limits**: Adjust max rounds based on query complexity
2. **Search Quality Scoring**: Rate search result quality to guide follow-ups
3. **Cross-Reference Validation**: Automatic fact-checking across sources
4. **Personalized Search Patterns**: Learn user preferences for search depth
5. **Real-Time Adaptation**: Modify search strategy based on result quality

## Implementation Files

- `search_assistant.py`: Core multi-round logic and function schemas
- `web_search.py`: Added `format_followup_results_for_llm()` method  
- `demo.py`: Enhanced with search summary capabilities
- `test_multiround_search.py`: Comprehensive testing suite

The multi-round search feature transforms the assistant from a single-shot search tool into an intelligent research assistant capable of iterative investigation and comprehensive information gathering.
