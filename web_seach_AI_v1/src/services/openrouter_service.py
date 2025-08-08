"""OpenRouter API service client."""

import json
import re
import time
from typing import Dict, Any, Optional

import requests
from tenacity import retry, stop_after_attempt, wait_exponential

from config.config import Config
from config.prompts import Prompts
from src.utils.exceptions import APIError, RetryExhaustedError
from src.utils.logger import get_logger
from src.utils.request_logger import request_logger


class OpenRouterService:
    """Service class for OpenRouter API interactions."""
    
    def __init__(self):
        self.base_url = Config.OPENROUTER_BASE_URL
        self.headers = Config.get_headers_openrouter()
        self.logger = get_logger(__name__)
    
    def _extract_keywords_from_response(self, response: str) -> str:
        """Extract keywords from a potentially verbose LLM response."""
        
        # Try to find keywords after "Keywords:" or similar patterns
        patterns = [
            r'Keywords?:\s*([^\n]+)',
            r'Search terms?:\s*([^\n]+)',
            r'Key terms?:\s*([^\n]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, response, re.IGNORECASE)
            if match:
                keywords_line = match.group(1).strip()
                # Clean up and return
                return self._clean_keywords(keywords_line)
        
        # If no pattern found, try to extract from the first few lines
        lines = response.split('\n')
        for line in lines[:5]:  # Check first 5 lines
            line = line.strip()
            if line and ',' in line and len(line) < 1000:  # Likely a keyword list
                return self._clean_keywords(line)
        
        # Fallback: take the first 500 characters and try to extract comma-separated terms
        truncated = response[:500]
        if ',' in truncated:
            return self._clean_keywords(truncated)
        
        # Final fallback: generate basic keywords from the original query
        self.logger.warning("Could not extract keywords from LLM response, using fallback")
        return "AI models, OpenAI, machine learning, deep learning, neural networks"
    
    def _clean_keywords(self, keywords_text: str) -> str:
        """Clean and standardize keyword text."""
        # Remove common prefixes/suffixes
        keywords_text = re.sub(r'^(Keywords?:?|Search terms?:?|Key terms?:?)\s*', '', keywords_text, flags=re.IGNORECASE)
        
        # Split by comma and clean each keyword
        keywords = [kw.strip() for kw in keywords_text.split(',')]
        
        # Remove empty keywords and overly long ones
        keywords = [kw for kw in keywords if kw and len(kw) <= 100]
        
        # Take only the first 20 keywords to keep it manageable
        keywords = keywords[:20]
        
        return ', '.join(keywords)
        
    @retry(
        stop=stop_after_attempt(Config.MAX_RETRIES),
        wait=wait_exponential(multiplier=Config.RETRY_DELAY, max=10)
    )
    def _make_request(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Make HTTP request to OpenRouter API with retry logic."""
        start_time = time.time()
        
        try:
            self.logger.debug(f"Making OpenRouter API request: {json.dumps(payload, indent=2)}")
            
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=self.headers,
                json=payload,
                timeout=Config.REQUEST_TIMEOUT
            )
            
            processing_time_ms = (time.time() - start_time) * 1000
            
            # Log response status
            self.logger.debug(f"OpenRouter API response status: {response.status_code}")
            
            if response.status_code == 200:
                response_data = response.json()
                self.logger.debug("OpenRouter API request successful")
                
                # Log successful API call
                request_logger.log_api_call(
                    service="OpenRouter",
                    endpoint="chat/completions",
                    request_data=payload,
                    response_data={
                        "status_code": response.status_code,
                        "model": payload.get("model"),
                        "response_length": len(response_data.get('choices', [{}])[0].get('message', {}).get('content', '')) if response_data.get('choices') else 0,
                        "usage": response_data.get('usage', {})
                    },
                    processing_time_ms=processing_time_ms
                )
                
                return response_data
            
            # Handle different error status codes
            error_msg = f"OpenRouter API error: {response.status_code}"
            if response.text:
                error_msg += f" - {response.text}"
            
            # Log failed API call
            request_logger.log_api_call(
                service="OpenRouter",
                endpoint="chat/completions",
                request_data=payload,
                processing_time_ms=processing_time_ms,
                error=error_msg
            )
            
            self.logger.error(error_msg)
            raise APIError(error_msg, response.status_code, response.text)
            
        except requests.exceptions.RequestException as e:
            processing_time_ms = (time.time() - start_time) * 1000
            error_msg = f"OpenRouter API request failed: {str(e)}"
            
            # Log failed API call
            request_logger.log_api_call(
                service="OpenRouter",
                endpoint="chat/completions",
                request_data=payload,
                processing_time_ms=processing_time_ms,
                error=error_msg
            )
            
            self.logger.error(error_msg)
            raise APIError(error_msg)
    
    def generate_completion(
        self,
        prompt: str,
        model: str,
        max_tokens: Optional[int] = None,
        temperature: float = 0.3
    ) -> str:
        """Generate completion using OpenRouter API."""
        
        max_tokens = max_tokens or Config.MAX_TOKENS
        
        payload = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_tokens": max_tokens,
            "temperature": temperature
        }
        
        try:
            response_data = self._make_request(payload)
            
            # Extract content from response
            if 'choices' in response_data and len(response_data['choices']) > 0:
                content = response_data['choices'][0]['message']['content']
                self.logger.info(f"Generated completion using model {model}: {len(content)} characters")
                return content.strip()
            else:
                raise APIError("No completion generated in OpenRouter response")
                
        except Exception as e:
            if isinstance(e, APIError):
                raise
            
            self.logger.error(f"Error generating completion: {str(e)}")
            raise APIError(f"Failed to generate completion: {str(e)}")
    
    def generate_keywords(self, query: str) -> str:
        """Generate keywords using the configured keyword model."""
        formatted_prompt = Prompts.format_keyword_prompt(query)
        raw_response = self.generate_completion(formatted_prompt, Config.KEYWORD_MODEL, temperature=0.1)
        
        # Extract keywords from potentially verbose response
        keywords = self._extract_keywords_from_response(raw_response)
        self.logger.info(f"Extracted keywords: {keywords[:200]}{'...' if len(keywords) > 200 else ''}")
        return keywords
    
    def generate_critique(self, prompt: str) -> str:
        """Generate critique using the configured critic model."""
        return self.generate_completion(prompt, Config.CRITIC_MODEL)
    
    def generate_final_response(self, prompt: str) -> str:
        """Generate final response using the configured final model."""
        return self.generate_completion(prompt, Config.FINAL_MODEL)
