"""Logging configuration and utilities."""

import logging
import sys
from pathlib import Path
from typing import Optional

from config.config import Config


def setup_logging(
    level: str = None,
    log_file: Optional[str] = None,
    logger_name: str = "web_search_ai"
) -> logging.Logger:
    """Setup logging configuration."""
    
    # Use config values if not provided
    level = level or Config.LOG_LEVEL
    log_file = log_file or Config.LOG_FILE
    
    # Convert string level to logging constant
    numeric_level = getattr(logging, level.upper(), logging.INFO)
    
    # Create logger
    logger = logging.getLogger(logger_name)
    logger.setLevel(numeric_level)
    
    # Remove existing handlers to avoid duplicates
    logger.handlers.clear()
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(numeric_level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler (if specified)
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        file_handler = logging.FileHandler(log_path)
        file_handler.setLevel(numeric_level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


# Global logger instance
_logger: Optional[logging.Logger] = None


def get_logger(name: str = "web_search_ai") -> logging.Logger:
    """Get or create logger instance."""
    global _logger
    
    if _logger is None:
        _logger = setup_logging(logger_name=name)
    
    return _logger
