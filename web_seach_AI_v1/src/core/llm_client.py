"""Core logic for LLM client interactions."""
from typing import Optional
from config.prompts import Prompts
from src.services.openrouter_service import OpenRouterService


class LLMClient:
    """Client for interacting with LLMs via OpenRouter service."""
    
    def __init__(self, service: Optional[OpenRouterService] = None):
        self.service = service or OpenRouterService()
    
    def generate_keywords(self, query: str) -> str:
        """Generate keywords using LLM through OpenRouter."""
        return self.service.generate_keywords(query)
    
    def generate_critique(self, query: str, results_summary: str) -> str:
        """Generate critique using LLM through OpenRouter."""
        prompt = Prompts.format_critic_prompt(query, results_summary)
        return self.service.generate_critique(prompt)
    
    def generate_final_response(self, query: str, combined_results: str) -> str:
        """Generate final response using LLM through OpenRouter."""
        prompt = Prompts.format_synthesis_prompt(query, combined_results)
        return self.service.generate_final_response(prompt)

