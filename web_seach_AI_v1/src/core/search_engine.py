"""Multi-round search feature orchestrator."""

import time
from typing import List
from datetime import datetime

from src.core.storage import SearchResultStorage
from src.core.llm_client import LLMClient
from src.services.tavily_service import TavilyService
from src.services.critic_service import CriticService
from src.models.search_result import SearchRoundResult
from src.models.response import FinalResponse
from src.models.request import UserRequest
from src.utils.logger import get_logger
from src.utils.validators import validate_user_request, validate_keywords
from src.utils.request_logger import request_logger


class MultiRoundSearchEngine:
    """Main orchestrator for handling multi-round web search using AI."""
    
    def __init__(
        self,
        storage: SearchResultStorage = None,
        llm_client: LLMClient = None,
        tavily_service: TavilyService = None,
        critic_service: CriticService = None
    ):
        self.storage = storage or SearchResultStorage()
        self.llm_client = llm_client or LLMClient()
        self.tavily_service = tavily_service or TavilyService()
        self.critic_service = critic_service or CriticService(self.llm_client.service)
        self.logger = get_logger(__name__)
    
    def _limit_query_length(self, keywords: List[str], max_length: int = 350) -> str:
        """Limit query length to fit within Tavily API constraints."""
        query = ""
        for keyword in keywords:
            potential_query = f"{query}, {keyword}" if query else keyword
            if len(potential_query) <= max_length:
                query = potential_query
            else:
                break
        
        # Ensure we have at least one keyword even if it's long
        if not query and keywords:
            query = keywords[0][:max_length]
        
        self.logger.debug(f"Limited query length to {len(query)} characters: {query}")
        return query
    
    def process_request(self, user_query: str) -> FinalResponse:
        """Main entry point to process a user's request through multi-round search."""
        
        # Validate request
        request = UserRequest(query=user_query)
        
        # Round 1: Generate initial keywords
        initial_keywords_raw = self.llm_client.generate_keywords(request.query)
        self.logger.info(f"Round 1 raw keywords: {initial_keywords_raw}")
        
        # Validate and clean keywords
        try:
            validated_keywords_1 = validate_keywords(initial_keywords_raw)
            initial_keywords_clean = self._limit_query_length(validated_keywords_1)
            self.logger.info(f"Round 1 validated keywords: {initial_keywords_clean}")
        except Exception as e:
            self.logger.warning(f"Keyword validation failed for round 1: {e}. Using raw keywords.")
            validated_keywords_1 = initial_keywords_raw.split(', ')
            initial_keywords_clean = self._limit_query_length(validated_keywords_1)
        
        # Perform initial search
        search_results_1 = self.tavily_service.search(initial_keywords_clean)
        
        # Get Tavily answer if available
        tavily_answer_1 = getattr(self.tavily_service, 'last_answer', '')
        metadata_1 = {'tavily_answer': tavily_answer_1} if tavily_answer_1 else {}
        
        search_round_1 = SearchRoundResult(
            round_number=1,
            keywords=validated_keywords_1,
            timestamp=datetime.now(),
            results=search_results_1,
            metadata=metadata_1
        )
        
        # Save first round results
        self.storage.save_search_round(user_query, search_round_1)
        self.logger.info("Completed round 1 of search")

        # Critic evaluation
        new_keywords_raw = self.critic_service.evaluate_and_generate_new_keywords(request.query, search_round_1)
        self.logger.info(f"Round 2 raw keywords: {new_keywords_raw}")
        
        # Validate and clean keywords for round 2
        try:
            validated_keywords_2 = validate_keywords(new_keywords_raw)
            new_keywords_clean = self._limit_query_length(validated_keywords_2)
            self.logger.info(f"Round 2 validated keywords: {new_keywords_clean}")
        except Exception as e:
            self.logger.warning(f"Keyword validation failed for round 2: {e}. Using raw keywords.")
            validated_keywords_2 = new_keywords_raw.split(', ')
            new_keywords_clean = self._limit_query_length(validated_keywords_2)
        
        # Round 2: Refined search
        search_results_2 = self.tavily_service.search(new_keywords_clean)
        search_round_2 = SearchRoundResult(
            round_number=2,
            keywords=validated_keywords_2,
            timestamp=datetime.now(),
            results=search_results_2
        )
        
        # Save second round results
        self.storage.save_search_round(user_query, search_round_2)
        self.logger.info("Completed round 2 of search")
        
        # Synthesize final response
        final_response_text = self.llm_client.generate_final_response(
            request.query, 
            f"Round 1 results: {search_round_1.get_content_summary()}\n\nRound 2 results: {search_round_2.get_content_summary()}"
        )
        
        final_response = FinalResponse(
            user_query=request.query,
            response_text=final_response_text,
            search_rounds=[search_round_1, search_round_2],
            timestamp=datetime.now()
        )
        
        # Save combined results
        self.storage.save_combined_results(user_query, [search_round_1, search_round_2])
        
        return final_response

    def handle_request(self, user_request: str) -> str:
        """Handle a request and provide a direct response as a string output."""
        start_time = time.time()
        
        # Start logging session
        session_id = request_logger.start_session(user_request)
        
        try:
            # Log processing steps
            request_logger.log_processing_step(
                component="MultiRoundSearchEngine",
                step_name="start_processing",
                input_data={"user_request": user_request},
                metadata={"session_id": session_id}
            )
            
            final_response = self.process_request(user_request)
            
            # Calculate total processing time
            total_processing_time_ms = (time.time() - start_time) * 1000
            
            # Formatted output with sources
            response_with_sources = (
                f"Final Response:\n{final_response.response_text}\n\nSources:\n" +
                '\n'.join(final_response.get_sources())
            )
            
            # Log final response
            request_logger.log_final_response(
                user_query=user_request,
                final_response=response_with_sources,
                total_processing_time_ms=total_processing_time_ms,
                metadata={
                    "session_id": session_id,
                    "search_rounds": len(final_response.search_rounds),
                    "total_sources": len(final_response.get_sources()),
                    "response_length": len(final_response.response_text)
                }
            )
            
            return response_with_sources
            
        except Exception as e:
            total_processing_time_ms = (time.time() - start_time) * 1000
            error_msg = f"An error occurred while processing the request: {str(e)}"
            
            # Log error
            request_logger.log_request_response(
                level=request_logger.LogLevel.ERROR,
                component="MultiRoundSearchEngine",
                request_type="handle_request",
                request_data={"user_request": user_request},
                processing_time_ms=total_processing_time_ms,
                error=str(e),
                metadata={"session_id": session_id}
            )
            
            self.logger.error(f"Error handling request: {str(e)}")
            return error_msg
