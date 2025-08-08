"""Tavily API service client."""

import json
import time
from typing import Dict, Any, Optional, List

import requests
from tenacity import retry, stop_after_attempt, wait_exponential

from config.config import Config
from src.models.search_result import SearchResult
from src.utils.exceptions import APIError
from src.utils.logger import get_logger
from src.utils.request_logger import request_logger


class TavilyService:
    """Service class for Tavily API interactions."""
    
    def __init__(self):
        self.base_url = Config.TAVILY_BASE_URL
        self.max_results = Config.MAX_SEARCH_RESULTS
        self.api_key = Config.TAVILY_API_KEY
        self.headers = {"Content-Type": "application/json"}
        self.logger = get_logger(__name__)
        
    @retry(
        stop=stop_after_attempt(Config.MAX_RETRIES),
        wait=wait_exponential(multiplier=Config.RETRY_DELAY, max=10)
    )
    def _make_search_request(self, query: str, num_results: int) -> Dict[str, Any]:
        """Make HTTP request to Tavily API with retry logic."""
        start_time = time.time()
        
        try:
            payload = {
                "api_key": self.api_key,
                "query": query,
                "search_depth": "advanced",
                "max_results": num_results,
                "include_answer": True,
                "include_images": False,
                "include_raw_content": False
            }
            
            self.logger.debug(f"Making Tavily API search request: {json.dumps(payload, indent=2)}")
            
            response = requests.post(
                f"{self.base_url}/search",
                headers=self.headers,
                json=payload,
                timeout=Config.REQUEST_TIMEOUT
            )
            
            processing_time_ms = (time.time() - start_time) * 1000
            
            self.logger.debug(f"Tavily API response status: {response.status_code}")
            
            if response.status_code == 200:
                response_data = response.json()
                self.logger.debug("Tavily API search request successful")
                
                # Log successful API call
                request_logger.log_api_call(
                    service="Tavily",
                    endpoint="search",
                    request_data=payload,
                    response_data={
                        "status_code": response.status_code,
                        "results_count": len(response_data.get('results', [])),
                        "has_answer": bool(response_data.get('answer')),
                        "answer_length": len(response_data.get('answer', '')),
                        "response_time": response_data.get('response_time')
                    },
                    processing_time_ms=processing_time_ms
                )
                
                return response_data
            
            error_msg = f"Tavily API error: {response.status_code}"
            if response.text:
                error_msg += f" - {response.text}"
            
            # Log failed API call
            request_logger.log_api_call(
                service="Tavily",
                endpoint="search",
                request_data=payload,
                processing_time_ms=processing_time_ms,
                error=error_msg
            )
            
            self.logger.error(error_msg)
            raise APIError(error_msg, response.status_code, response.text)
            
        except requests.exceptions.RequestException as e:
            processing_time_ms = (time.time() - start_time) * 1000
            error_msg = f"Tavily API search request failed: {str(e)}"
            
            # Log failed API call
            request_logger.log_api_call(
                service="Tavily",
                endpoint="search",
                request_data=payload,
                processing_time_ms=processing_time_ms,
                error=error_msg
            )
            
            self.logger.error(error_msg)
            raise APIError(error_msg)
    
    def search(self, keywords: str) -> List[SearchResult]:
        """Perform search using Tavily API and return a list of SearchResult objects."""
        try:
            response_data = self._make_search_request(keywords, self.max_results)
            
            if 'results' not in response_data:
                raise APIError("No results in Tavily API response")

            # Extract the answer if available and store it for later use
            tavily_answer = response_data.get('answer', '')
            self.last_answer = tavily_answer  # Store for potential use by caller
            
            if tavily_answer:
                self.logger.info(f"Tavily provided answer: {tavily_answer[:100]}{'...' if len(tavily_answer) > 100 else ''}")

            results = [
                SearchResult(
                    title=result.get('title', 'No Title'),
                    url=result.get('url', ''),
                    content=result.get('content', result.get('snippet', '')),  # Use content field, fallback to snippet
                    score=result.get('score'),
                    published_date=result.get('published_date')
                )
                for result in response_data['results']
            ]
            
            self.logger.info(f"Tavily search completed: {len(results)} results found with {'answer' if tavily_answer else 'no answer'}")
            return results
        except Exception as e:
            self.logger.error(f"Error in Tavily search: {str(e)}")
            raise APIError(f"Failed Tavily search: {str(e)}")

