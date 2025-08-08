"""Critic evaluation service."""

from typing import Any, Optional, Tuple
import re

from config.prompts import Prompts
from config.config import Config
from src.models.search_result import SearchRoundResult
from src.services.openrouter_service import OpenRouterService
from src.utils.logger import get_logger


class CriticService:
    """Service for performing critic evaluations and identifying search gaps."""
    
    def __init__(self, openrouter_service: OpenRouterService):
        self.openrouter_service = openrouter_service
        self.logger = get_logger(__name__)
    
    def evaluate_and_generate_new_keywords(
        self,
        user_request: str,
        initial_results: SearchRoundResult
    ) -> str:
        """Evaluate initial search results and generate new keywords."""
        
        # Create a summary of the initial search results
        results_summary = initial_results.get_content_summary(max_length=Config.MAX_SUMMARY_LENGTH)
        
        # Format prompt for critic evaluation
        prompt = Prompts.format_critic_prompt(user_request, results_summary)
        
        # Execute critic evaluation to identify gaps
        critique = self.openrouter_service.generate_critique(prompt)
        
        # Log critique response
        self.logger.debug(f"Critique from evaluator: {critique}")
        
        # Generate new keywords based on critique
        keyword_prompt = Prompts.format_keyword_from_critique_prompt(critique)
        new_keywords = self.openrouter_service.generate_completion(
            keyword_prompt, 
            Config.KEYWORD_MODEL,
            temperature=0.1
        )
        
        self.logger.info(f"Generated new keywords after critique evaluation: {new_keywords}")
        
        return new_keywords
