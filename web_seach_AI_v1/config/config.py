"""Configuration settings for Web Search AI."""

import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv, find_dotenv

# Load environment variables with explicit path and override
env_file = find_dotenv()
if env_file:
    load_dotenv(env_file, override=True)
else:
    # Fallback to looking for .env in current directory
    load_dotenv('.env', override=True)


class Config:
    """Configuration class for Web Search AI."""
    
    # API Keys
    OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY", "")
    TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY", "")
    
    # API Endpoints
    OPENROUTER_BASE_URL: str = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
    TAVILY_BASE_URL: str = os.getenv("TAVILY_BASE_URL", "https://api.tavily.com")
    
    # Model Configuration (as specified in plan.md)
    KEYWORD_MODEL: str = os.getenv("KEYWORD_MODEL", "qwen/qwen3-14b:free")
    CRITIC_MODEL: str = os.getenv("CRITIC_MODEL", "google/gemini-2.5-flash-lite")
    FINAL_MODEL: str = os.getenv("FINAL_MODEL", "moonshotai/kimi-k2")
    
    # Search Configuration
    MAX_SEARCH_RESULTS: int = int(os.getenv("MAX_SEARCH_RESULTS", "10"))
    SEARCH_CACHE_DIR: Path = Path(os.getenv("SEARCH_CACHE_DIR", "./search_cache"))
    MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", "4000"))
    
    # Content Limits
    MAX_CONTENT_PER_RESULT: int = int(os.getenv("MAX_CONTENT_PER_RESULT", "2000"))
    MAX_SUMMARY_LENGTH: int = int(os.getenv("MAX_SUMMARY_LENGTH", "8000"))
    
    # Retry Configuration
    MAX_RETRIES: int = 3
    RETRY_DELAY: float = 1.0
    BACKOFF_FACTOR: float = 2.0
    
    # Timeout Configuration
    REQUEST_TIMEOUT: int = 30
    
    # Logging Configuration
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: Optional[str] = os.getenv("LOG_FILE")
    
    @classmethod
    def validate(cls) -> None:
        """Validate required configuration."""
        if not cls.OPENROUTER_API_KEY:
            raise ValueError("OPENROUTER_API_KEY is required")
        if not cls.TAVILY_API_KEY:
            raise ValueError("TAVILY_API_KEY is required")
        
        # Ensure search cache directory exists
        cls.SEARCH_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def get_headers_openrouter(cls) -> dict:
        """Get headers for OpenRouter API calls."""
        return {
            "Authorization": f"Bearer {cls.OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/web-search-ai",
            "X-Title": "Web Search AI"
        }

    @classmethod
    def get_headers_tavily(cls) -> dict:
        """Get headers for Tavily API calls."""
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {cls.TAVILY_API_KEY}"
        }
