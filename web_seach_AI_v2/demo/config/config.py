"""
Configuration file for Web Search AI Assistant
Contains all hyper-parameters and settings for the application
"""

# ===== API Configuration =====
API_CONFIG = {
    # Tavily Search API
    "tavily_base_url": "https://api.tavily.com",
    "tavily_timeout": 30,  # seconds
    
    # OpenRouter API
    "openrouter_base_url": "https://openrouter.ai/api/v1",
}

# ===== Search Configuration =====
SEARCH_CONFIG = {
    # Basic search parameters
    "default_num_results": 5,  # Default number of results per search
    "search_depth": "advanced",  # Tavily search depth
    "include_answer": True,  # Include AI-generated answer
    "include_raw_content": False,  # Include raw content
    
    # Multi-query search limits
    "max_queries_initial": 5,  # Maximum queries in initial search
    "max_queries_followup": 3,  # Maximum queries in follow-up search
    
    # Results per query in different contexts
    "results_per_query_initial": 3,  # Results per query in initial search
    "results_per_query_followup": 2,  # Results per query in follow-up search
    
    # Multi-round search configuration
    "max_search_rounds": 3,  # Maximum search rounds per conversation
}

# ===== LLM Configuration =====
LLM_CONFIG = {
    # Model selection
    "model": "anthropic/claude-sonnet-4",
    
    # Generation parameters
    "temperature": 0.1,  # Lower values for more consistent responses
    "max_tokens_regular": 2000,  # Max tokens for regular responses
    "max_tokens_final": 4000,  # Max tokens for final comprehensive responses
    
    # Tool usage
    "tool_choice": "auto",  # Let the model decide when to use tools
}

# ===== Content Formatting Configuration =====
FORMATTING_CONFIG = {
    # Content truncation lengths for different contexts
    "content_preview_length": 300,  # Standard content preview length
    "multi_query_content_length": 1000,  # Content length in multi-query results
    "followup_content_length": 1000,  # Content length in follow-up results
    
    # Result display limits
    "max_results_display": 10,  # Maximum results to display per query
    
    # Formatting templates
    "search_result_template": {
        "title_prefix": "",
        "url_prefix": "   URL: ",
        "content_prefix": "   Content: ",
        "score_prefix": "   Relevance Score: "
    }
}

# ===== System Prompts and Messages =====
PROMPT_CONFIG = {
    # Date formatting
    "date_format": "%B %d, %Y",  # Format for current date in system prompt
    
    # System prompt components
    "enable_multi_round_emphasis": True,  # Emphasize multi-round search capabilities
    "encourage_followup_searches": True,  # Encourage follow-up searches
    "max_search_examples": 4,  # Number of search examples in system prompt
}

# ===== Error Handling Configuration =====
ERROR_CONFIG = {
    # Retry configuration
    "max_retries": 3,  # Maximum retry attempts for failed requests
    "retry_delay": 1,  # Delay between retries (seconds)
    
    # Error message truncation
    "max_error_message_length": 200,  # Maximum length of error messages
    
    # Fallback behavior
    "fallback_to_single_query": True,  # Fallback to single query on multi-query failure
}

# ===== Development and Testing Configuration =====
DEV_CONFIG = {
    # Debug settings
    "debug_mode": False,  # Enable detailed debug output
    "log_search_details": True,  # Log search round details
    "log_api_calls": False,  # Log API call details (sensitive)
    
    # Testing parameters
    "test_timeout": 60,  # Timeout for test queries (seconds)
    "test_success_rate_threshold": 60,  # Minimum success rate for multi-round tests (%)
}

# ===== Feature Flags =====
FEATURE_FLAGS = {
    # Search features
    "enable_multi_round_search": True,
    "enable_followup_search": True,
    "enable_query_optimization": True,
    
    # Response features
    "enable_search_summary": True,
    "enable_result_ranking": True,
    "enable_content_filtering": True,
    
    # UI features
    "show_search_progress": True,
    "show_round_details": True,
    "show_query_details": True,
}

# ===== Function Schema Configuration =====
FUNCTION_SCHEMA_CONFIG = {
    # web_search function limits
    "web_search_min_queries": 1,
    "web_search_max_queries": 5,
    "web_search_default_results": 3,
    
    # search_followup function limits
    "followup_min_queries": 1,
    "followup_max_queries": 3,
    "followup_default_results": 2,
    
    # Function descriptions and parameters
    "function_descriptions": {
        "web_search": "Search the web for current information, recent events, news, or specific facts that require up-to-date data. Use this when the user asks about recent developments, current events, latest news, or information that changes frequently. You can provide multiple related queries to get comprehensive results.",
        "search_followup": "Perform additional follow-up searches based on previous search results. Use this when initial search results suggest you need more specific information, clarification on certain points, or deeper investigation into particular aspects. This enables multi-round search capabilities."
    }
}

# ===== Validation Rules =====
VALIDATION_RULES = {
    # Input validation
    "min_query_length": 3,  # Minimum query length
    "max_query_length": 500,  # Maximum query length
    "max_queries_total": 15,  # Maximum total queries per conversation
    
    # Output validation
    "min_results_required": 1,  # Minimum results to consider search successful
    "max_content_length": 10000,  # Maximum content length for safety
}

# ===== Helper Functions =====
def get_search_config():
    """Get search configuration dictionary"""
    return SEARCH_CONFIG.copy()

def get_llm_config():
    """Get LLM configuration dictionary"""
    return LLM_CONFIG.copy()

def get_formatting_config():
    """Get formatting configuration dictionary"""
    return FORMATTING_CONFIG.copy()

def get_all_config():
    """Get all configuration as a single dictionary"""
    return {
        "api": API_CONFIG,
        "search": SEARCH_CONFIG,
        "llm": LLM_CONFIG,
        "formatting": FORMATTING_CONFIG,
        "prompts": PROMPT_CONFIG,
        "errors": ERROR_CONFIG,
        "dev": DEV_CONFIG,
        "features": FEATURE_FLAGS,
        "functions": FUNCTION_SCHEMA_CONFIG,
        "validation": VALIDATION_RULES,
    }

# ===== Configuration Validation =====
def validate_config():
    """Validate configuration values"""
    errors = []
    
    # Validate search configuration
    if SEARCH_CONFIG["max_search_rounds"] <= 0:
        errors.append("max_search_rounds must be positive")
    
    if SEARCH_CONFIG["default_num_results"] <= 0:
        errors.append("default_num_results must be positive")
    
    # Validate LLM configuration
    if LLM_CONFIG["temperature"] < 0 or LLM_CONFIG["temperature"] > 2:
        errors.append("temperature must be between 0 and 2")
    
    if LLM_CONFIG["max_tokens_regular"] <= 0:
        errors.append("max_tokens_regular must be positive")
    
    # Validate formatting configuration
    if FORMATTING_CONFIG["content_preview_length"] <= 0:
        errors.append("content_preview_length must be positive")
    
    if errors:
        raise ValueError(f"Configuration validation failed: {'; '.join(errors)}")
    
    return True

# Validate configuration on import
if __name__ != "__main__":
    validate_config()
