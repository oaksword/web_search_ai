# Multi-Round Search Feature Execution Plan

## Overview
This plan outlines the step-by-step implementation of a multi-round web search process for AI assistants. The system uses OpenRouter API for all LLM calls, Tavily API for web searches, and local storage for search results. The process handles user requests that require web searching, ensuring iterative refinement for completeness.

## Prerequisites
- **API Keys**: Obtain keys for OpenRouter API (for LLMs) and Tavily API (for web search).
- **Libraries**: Install necessary Python packages:
  - `requests` or `httpx` for API calls.
  - `json` for data handling.
  - `os` or `pickle` for local storage (e.g., saving search results as JSON files).
- **LLM Models**:
  - Keyword Generator: Qwen 3 14B (free tier via OpenRouter).
  - Critic LLM: Gemini 2.5 Flash Lite (affordable and fast via OpenRouter).
  - Final LLM: Kimi K2 (via OpenRouter).
- **Local Storage**: Use a directory (e.g., `./search_cache/`) to store search results from each round.

## Step-by-Step Execution Flow

1. **Receive User Request**
   - Input: User's query (string).
   - Action: Accept the request as is, assuming it requires web search.
   - Output: Cleaned request string.
   - Implementation Notes:
     - Define a function `parse_user_request(query: str) -> str` to optionally clean or preprocess the input (e.g., trim whitespace).

2. **Generate Initial Keywords**
   - Input: User request.
   - Action: Call OpenRouter API with Qwen 3 14B.
     - Prompt: "Convert this user request into a list of relevant search keywords: [request]. Output as a comma-separated string."
   - Output: Keywords (e.g., "keyword1, keyword2").
   - Implementation Notes:
     - Function: `generate_keywords(request: str, model: str = 'qwen-3-14b') -> str`.
     - Use OpenRouter endpoint: POST to `/api/v1/chat/completions` with model and prompt.

3. **Perform Initial Web Search**
   - Input: Keywords from Step 2.
   - Action: Call Tavily API to fetch results.
     - Query Tavily with keywords; limit results (e.g., top 5-10).
     - Store results locally (e.g., as JSON: {"round": 1, "results": [...]}).
   - Output: List of search results (summaries, URLs, content snippets).
   - Implementation Notes:
     - Function: `tavily_search(keywords: str, num_results: int = 10) -> dict`.
     - Tavily endpoint: Use their search API (e.g., `/search`).
     - Save to file: `save_search_results(results: dict, round: int)`.

4. **Critic Evaluation for Gaps**
   - Input: User request + Initial search results (loaded from local storage).
   - Action: Call OpenRouter API with Gemini 2.5 Flash Lite.
     - Prompt: "Review this user request: [request]. Here are the search results: [results]. Identify crucial information that is lacking and suggest directions for further search (e.g., new keywords or topics)."
   - Output: Critique response (string) indicating gaps and suggestions.
   - Implementation Notes:
     - Function: `critic_evaluate(request: str, results: dict, model: str = 'gemini-2.5-flash-lite') -> str`.
     - Format results input as concatenated strings for prompt efficiency.

5. **Generate Second-Round Keywords**
   - Input: Critique response from Step 4.
   - Action: Call OpenRouter API with Qwen 3 14B (same as Step 2).
     - Prompt: "Based on this critique for further search: [critique]. Generate new or refined keywords: Output as a comma-separated string."
   - Output: New keywords.
   - Implementation Notes:
     - Reuse `generate_keywords` function, but input critique instead of request.

6. **Perform Second-Round Web Search**
   - Input: New keywords from Step 5.
   - Action: Call Tavily API again.
     - Fetch and store results locally (e.g., {"round": 2, "results": [...]}).
   - Output: Second set of search results.
   - Implementation Notes:
     - Reuse `tavily_search` and `save_search_results` with round=2.

7. **Synthesize Final Response**
   - Input: Combined search results from both rounds (load from local storage) + User request.
   - Action: Call OpenRouter API with Kimi K2.
     - Prompt: "Based on this user request: [request] and the following search results from two rounds: [combined_results]. Provide a comprehensive and accurate response."
   - Output: Final assistant response (string).
   - Implementation Notes:
     - Function: `generate_final_response(request: str, combined_results: dict, model: str = 'kimi-k2') -> str`.
     - Combine results: Load both rounds and merge into a single dict or string.

8. **Output to User**
   - Action: Return the final response.
   - Optional: Include citations or links from search results.

## Error Handling and Edge Cases
- **API Failures**: Implement retries (e.g., exponential backoff) for OpenRouter and Tavily calls.
- **No Gaps Found**: If critic LLM indicates no further search needed, skip Steps 5-6 and proceed to final synthesis with only first-round results.
- **Cost Management**: Track token usage in OpenRouter calls; set max_tokens limits.
- **Rate Limits**: Handle API rate limits with sleeps or queues.
- **Validation**: After each LLM call, validate output (e.g., ensure keywords are comma-separated).

## Modular Code Structure
- **Main Script**: `multi_round_search.py`
  - Define functions for each step.
  - Main loop: `process_request(query: str) -> str` orchestrating all steps.
- **Config File**: `config.py` for API keys, model names, prompts (to allow easy customization).
- **Testing**: 
  - Unit tests for each function (e.g., mock API responses).
  - End-to-end test with sample query like "Latest news on AI advancements".

## Potential Extensions
- **More Rounds**: Make iterative (e.g., loop until critic says complete).
- **User Feedback**: Allow mid-process user input.
- **Caching**: Avoid redundant searches by checking local cache first.
- **Logging**: Log all API calls and results for debugging.

