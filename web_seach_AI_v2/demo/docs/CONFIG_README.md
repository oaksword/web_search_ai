# Configuration System for Web Search AI

This document explains the configuration system implemented for the Web Search AI Assistant and how to modify various hyper-parameters.

## Overview

All hyper-parameters and settings have been centralized into a single configuration file: `config.py`. This makes it easy to tune the system's behavior without modifying the core application code.

## ⚠️ Parameter Status Legend

- ✅ **ACTIVE**: Currently used by the core application files
- 🚧 **FUTURE**: Defined but not yet implemented - reserved for future enhancements
- ⚙️ **PARTIALLY USED**: Some parameters in the section are used, others are for future use

## Configuration File Structure

The configuration is organized into several logical sections:

### 1. API Configuration (`API_CONFIG`) ✅ ACTIVE
- **tavily_base_url**: Base URL for Tavily search API ✅
- **tavily_timeout**: Request timeout in seconds (default: 30) ✅
- **openrouter_base_url**: Base URL for OpenRouter API ✅

### 2. Search Configuration (`SEARCH_CONFIG`) ✅ ACTIVE
- **default_num_results**: Default number of results per search (default: 5) ✅
- **search_depth**: Tavily search depth setting (default: "advanced") ✅
- **include_answer**: Whether to include AI-generated answers (default: True) ✅
- **include_raw_content**: Whether to include raw content (default: False) ✅
- **max_queries_initial**: Maximum queries in initial search (default: 5) 🚧
- **max_queries_followup**: Maximum queries in follow-up search (default: 3) 🚧
- **results_per_query_initial**: Results per query in initial search (default: 3) ✅
- **results_per_query_followup**: Results per query in follow-up search (default: 2) ✅
- **max_search_rounds**: Maximum search rounds per conversation (default: 3) ✅

### 3. LLM Configuration (`LLM_CONFIG`) ✅ ACTIVE
- **model**: OpenRouter model to use (default: "google/gemini-2.5-pro") ✅
- **temperature**: Generation temperature (default: 0.1) ✅
- **max_tokens_regular**: Max tokens for regular responses (default: 2000) ✅
- **max_tokens_final**: Max tokens for final comprehensive responses (default: 4000) ✅
- **tool_choice**: Tool usage strategy (default: "auto") ✅

### 4. Content Formatting Configuration (`FORMATTING_CONFIG`) ⚙️ PARTIALLY USED
- **content_preview_length**: Standard content preview length (default: 300) ✅
- **multi_query_content_length**: Content length in multi-query results (default: 1000) ✅
- **followup_content_length**: Content length in follow-up results (default: 1000) ✅
- **max_results_display**: Maximum results to display per query (default: 10) 🚧
- **search_result_template**: Formatting templates for search results ✅

### 5. System Prompts Configuration (`PROMPT_CONFIG`) ⚙️ PARTIALLY USED
- **date_format**: Date format for system prompt (default: "%B %d, %Y") ✅
- **enable_multi_round_emphasis**: Emphasize multi-round capabilities (default: True) 🚧
- **encourage_followup_searches**: Encourage follow-up searches (default: True) 🚧
- **max_search_examples**: Number of search examples in prompt (default: 4) 🚧

### 6. Error Handling Configuration (`ERROR_CONFIG`) 🚧 FUTURE
*All parameters in this section are for future enhancement - no error handling/retry logic implemented yet*
- **max_retries**: Maximum retry attempts for failed requests (default: 3) 🚧
- **retry_delay**: Delay between retries in seconds (default: 1) 🚧
- **max_error_message_length**: Maximum length of error messages (default: 200) 🚧
- **fallback_to_single_query**: Fallback behavior on multi-query failure (default: True) 🚧

### 7. Development Configuration (`DEV_CONFIG`) 🚧 FUTURE
*All parameters in this section are for future enhancement - no debug/logging controls implemented yet*
- **debug_mode**: Enable detailed debug output (default: False) 🚧
- **log_search_details**: Log search round details (default: True) 🚧
- **log_api_calls**: Log API call details (default: False) 🚧
- **test_timeout**: Timeout for test queries in seconds (default: 60) 🚧
- **test_success_rate_threshold**: Minimum success rate for multi-round tests (default: 60%) 🚧

### 8. Feature Flags (`FEATURE_FLAGS`) 🚧 FUTURE
*All feature toggles are for future enhancement - features are currently hardcoded as enabled/disabled*
- **enable_multi_round_search**: Enable multi-round search capabilities 🚧
- **enable_followup_search**: Enable follow-up search functionality 🚧
- **enable_query_optimization**: Enable query optimization features 🚧
- **enable_search_summary**: Show search summaries 🚧
- **enable_result_ranking**: Enable result ranking 🚧
- **enable_content_filtering**: Enable content filtering 🚧
- **show_search_progress**: Show search progress indicators 🚧
- **show_round_details**: Show round details 🚧
- **show_query_details**: Show query details 🚧

### 9. Function Schema Configuration (`FUNCTION_SCHEMA_CONFIG`) ✅ ACTIVE
- **web_search_min_queries**: Minimum queries for web search (default: 1) ✅
- **web_search_max_queries**: Maximum queries for web search (default: 5) ✅
- **web_search_default_results**: Default results per web search query (default: 3) ✅
- **followup_min_queries**: Minimum queries for follow-up search (default: 1) ✅
- **followup_max_queries**: Maximum queries for follow-up search (default: 3) ✅
- **followup_default_results**: Default results per follow-up query (default: 2) ✅
- **function_descriptions**: Function descriptions for the schema ✅

### 10. Validation Rules (`VALIDATION_RULES`) 🚧 FUTURE
*All parameters in this section are for future enhancement - no input/output validation implemented yet*
- **min_query_length**: Minimum query length (default: 3) 🚧
- **max_query_length**: Maximum query length (default: 500) 🚧
- **max_queries_total**: Maximum total queries per conversation (default: 15) 🚧
- **min_results_required**: Minimum results for successful search (default: 1) 🚧
- **max_content_length**: Maximum content length for safety (default: 10000) 🚧

## How to Modify Configuration

### 1. Basic Parameter Changes
To modify any parameter, simply edit the corresponding value in `config.py`:

```python
# Example: Change the number of search rounds
SEARCH_CONFIG = {
    "max_search_rounds": 5,  # Changed from 3 to 5
    # ... other parameters
}
```

### 2. Model Configuration
To use a different LLM model:

```python
LLM_CONFIG = {
    "model": "anthropic/claude-3-sonnet-20240229",  # Changed model
    "temperature": 0.2,  # Adjusted temperature
    # ... other parameters
}
```

### 3. Search Behavior Tuning
To make searches more comprehensive:

```python
SEARCH_CONFIG = {
    "max_queries_initial": 7,  # More initial queries
    "results_per_query_initial": 5,  # More results per query
    "max_search_rounds": 4,  # More rounds allowed
    # ... other parameters
}
```

### 4. Content Formatting
To adjust content truncation:

```python
FORMATTING_CONFIG = {
    "content_preview_length": 400,  # Longer previews
    "multi_query_content_length": 350,
    "followup_content_length": 300,
    # ... other parameters
}
```

## Configuration Validation

The system includes automatic configuration validation that checks:
- Parameter ranges (e.g., temperature between 0 and 2)
- Positive values where required
- Basic consistency checks

Validation runs automatically when importing the config module. You can also run it manually:

```python
from config import validate_config
validate_config()
```

## Helper Functions

The config module provides several helper functions:

```python
from config import get_search_config, get_llm_config, get_all_config

# Get specific configuration sections
search_config = get_search_config()
llm_config = get_llm_config()

# Get all configuration
all_config = get_all_config()
```

## Best Practices

### 1. Performance Tuning
- **Lower `max_search_rounds`** for faster responses
- **Increase `results_per_query_*`** for more comprehensive results
- **Adjust `max_tokens_*`** based on desired response length

### 2. Quality vs Speed Trade-offs
- **Higher `temperature`** for more creative responses (but less consistent)
- **More `max_queries_*`** for better coverage (but slower)
- **Longer `content_*_length`** for more context (but larger responses)

### 3. Development vs Production
- Enable `debug_mode` and `log_search_details` during development
- Disable detailed logging in production for performance
- Adjust `test_success_rate_threshold` based on your quality requirements

### 4. API Rate Limiting
- Adjust `tavily_timeout` based on your API plan
- Consider `max_retries` and `retry_delay` for reliability
- Balance `max_queries_*` with API rate limits

## Migration from Hardcoded Values

The following hardcoded values were migrated to configuration:

| Old Hardcoded Value | New Configuration Path |
|-------------------|----------------------|
| `num_results=5` | `SEARCH_CONFIG["default_num_results"]` |
| `temperature=0.1` | `LLM_CONFIG["temperature"]` |
| `max_tokens=2000` | `LLM_CONFIG["max_tokens_regular"]` |
| `max_search_rounds=3` | `SEARCH_CONFIG["max_search_rounds"]` |
| `content[:300]` | `FORMATTING_CONFIG["content_preview_length"]` |
| `timeout=30` | `API_CONFIG["tavily_timeout"]` |
| `"advanced"` search depth | `SEARCH_CONFIG["search_depth"]` |
| Model name | `LLM_CONFIG["model"]` |

## Testing Configuration Changes

After modifying configuration:

1. **Validate configuration**:
   ```bash
   python -c "from config import validate_config; validate_config()"
   ```

2. **Test imports**:
   ```bash
   python -c "from web_search import WebSearcher; from search_assistant import SearchAssistant"
   ```

3. **Run test suite**:
   ```bash
   python test_search.py
   python test_multi_query.py
   ```

4. **Check multi-round functionality**:
   ```bash
   python test_improved_multiround.py
   ```

## 🚧 Future Enhancement Summary

The following hyper-parameters are defined in `config.py` but **not currently used** by the core application files (`web_search.py`, `search_assistant.py`, `demo.py`). They are reserved for future enhancements:

### Unused Parameters for Future Implementation

**Error Handling & Reliability (4 parameters)**
- `ERROR_CONFIG["max_retries"]` - Retry logic for failed API requests
- `ERROR_CONFIG["retry_delay"]` - Delay between retry attempts
- `ERROR_CONFIG["max_error_message_length"]` - Error message truncation
- `ERROR_CONFIG["fallback_to_single_query"]` - Fallback behavior on multi-query failures

**Development & Debugging (5 parameters)**
- `DEV_CONFIG["debug_mode"]` - Debug output control
- `DEV_CONFIG["log_search_details"]` - Search logging control
- `DEV_CONFIG["log_api_calls"]` - API call logging
- `DEV_CONFIG["test_timeout"]` - Testing functionality
- `DEV_CONFIG["test_success_rate_threshold"]` - Testing quality thresholds

**Feature Toggles (9 parameters)**
- `FEATURE_FLAGS["enable_multi_round_search"]` - Toggle multi-round capability
- `FEATURE_FLAGS["enable_followup_search"]` - Toggle follow-up searches
- `FEATURE_FLAGS["enable_query_optimization"]` - Query optimization features
- `FEATURE_FLAGS["enable_search_summary"]` - Search summary display
- `FEATURE_FLAGS["enable_result_ranking"]` - Result ranking algorithms
- `FEATURE_FLAGS["enable_content_filtering"]` - Content filtering
- `FEATURE_FLAGS["show_search_progress"]` - Progress indicators
- `FEATURE_FLAGS["show_round_details"]` - Round detail display
- `FEATURE_FLAGS["show_query_details"]` - Query detail display

**Input/Output Validation (5 parameters)**
- `VALIDATION_RULES["min_query_length"]` - Query length validation
- `VALIDATION_RULES["max_query_length"]` - Query length limits
- `VALIDATION_RULES["max_queries_total"]` - Total query limits per conversation
- `VALIDATION_RULES["min_results_required"]` - Minimum result validation
- `VALIDATION_RULES["max_content_length"]` - Content safety limits

**Partial Implementation (4 parameters)**
- `SEARCH_CONFIG["max_queries_initial"]` - Initial search query limits (schema only)
- `SEARCH_CONFIG["max_queries_followup"]` - Follow-up query limits (schema only)
- `FORMATTING_CONFIG["max_results_display"]` - Display result limits
- `PROMPT_CONFIG["enable_multi_round_emphasis"]`, `["encourage_followup_searches"]`, `["max_search_examples"]` - System prompt customization

### Implementation Priority Suggestions

**High Priority**
1. **Error Handling** - Improve reliability with retry logic
2. **Input Validation** - Add safety checks for user inputs
3. **Feature Toggles** - Make features configurable for different use cases

**Medium Priority**
1. **Development Tools** - Add debug modes and logging controls
2. **Display Customization** - Make UI elements configurable

**Low Priority**
1. **Advanced Features** - Query optimization, result ranking, content filtering

This configuration system provides fine-grained control over all aspects of the Web Search AI Assistant while maintaining code clarity and ease of maintenance. The unused parameters provide a clear roadmap for future enhancements without requiring architectural changes.
