import os
import json
import requests
from typing import Dict, Any
from dotenv import load_dotenv
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from config import API_CONFIG, SEARCH_CONFIG, FORMATTING_CONFIG

# Load environment variables from config directory
config_dir = os.path.join(os.path.dirname(__file__), '..', 'config')
load_dotenv(os.path.join(config_dir, '.env'), override=True)

class WebSearcher:
    def __init__(self):
        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            raise ValueError("TAVILY_API_KEY environment variable is required")
        self.api_key = api_key
        self.base_url = API_CONFIG["tavily_base_url"]
    
    def search(self, query: str, num_results: int = None) -> Dict[str, Any]:
        if num_results is None:
            num_results = SEARCH_CONFIG["default_num_results"]
        try:
            headers = {
                "Content-Type": "application/json"
            }
            
            payload = {
                "api_key": self.api_key,
                "query": query,
                "search_depth": SEARCH_CONFIG["search_depth"],
                "max_results": num_results,
                "include_answer": SEARCH_CONFIG["include_answer"],
                "include_raw_content": SEARCH_CONFIG["include_raw_content"]
            }
            
            
            response = requests.post(
                f"{self.base_url}/search",
                json=payload,
                headers=headers,
                timeout=API_CONFIG["tavily_timeout"]
            )
            
            
            if response.status_code != 200:
                return {
                    "query": query,
                    "error": f"API request failed with status {response.status_code}: {response.text}",
                    "results": [],
                    "total_results": 0
                }
            
            data = response.json()
            
            results = []
            for result in data.get("results", []):
                results.append({
                    "title": result.get("title", ""),
                    "url": result.get("url", ""),
                    "content": result.get("content", ""),
                    "score": result.get("score", 0)
                })
            
            search_summary = {
                "query": query,
                "answer": data.get("answer", ""),
                "results": results,
                "total_results": len(results)
            }
            
            return search_summary
            
        except requests.exceptions.RequestException as e:
            error_msg = f"Network error: {str(e)}"
            return {
                "query": query,
                "error": error_msg,
                "results": [],
                "total_results": 0
            }
        except Exception as e:
            error_msg = f"Search failed: {str(e)}"
            return {
                "query": query,
                "error": error_msg,
                "results": [],
                "total_results": 0
            }
    
    def format_results_for_llm(self, search_data: Dict[str, Any]) -> str:
        if "error" in search_data:
            error_msg = f"Search Error: {search_data['error']}"
            return error_msg
        
        formatted = f"Search Query: {search_data['query']}\n"
        
        if search_data.get("answer"):
            formatted += f"AI Summary: {search_data['answer']}\n\n"
        
        formatted += f"Found {search_data['total_results']} results:\n\n"
        
        template = FORMATTING_CONFIG["search_result_template"]
        content_length = FORMATTING_CONFIG["content_preview_length"]
        
        for i, result in enumerate(search_data["results"], 1):
            formatted += f"{i}. {result['title']}\n"
            formatted += f"{template['url_prefix']}{result['url']}\n"
            formatted += f"{template['content_prefix']}{result['content'][:content_length]}...\n"
            formatted += f"{template['score_prefix']}{result['score']}\n\n"
        
        
        return formatted
    
    def format_multiple_results_for_llm(self, search_results_list: list[Dict[str, Any]]) -> str:
        """Format multiple search results from different queries for LLM consumption"""
        if not search_results_list:
            return "No search results available."
        
        formatted = "=== MULTI-QUERY SEARCH RESULTS ===\n\n"
        
        total_results = 0
        all_errors = []
        
        for query_idx, search_data in enumerate(search_results_list, 1):
            if "error" in search_data:
                all_errors.append(f"Query {query_idx} ({search_data['query']}): {search_data['error']}")
                continue
            
            formatted += f"--- QUERY {query_idx}: {search_data['query']} ---\n"
            
            if search_data.get("answer"):
                formatted += f"AI Summary: {search_data['answer']}\n\n"
            
            results = search_data.get("results", [])
            if results:
                formatted += f"Found {len(results)} results:\n\n"
                
                template = FORMATTING_CONFIG["search_result_template"]
                content_length = FORMATTING_CONFIG["multi_query_content_length"]
                
                for i, result in enumerate(results, 1):
                    result_num = total_results + i
                    formatted += f"{result_num}. {result['title']}\n"
                    formatted += f"{template['url_prefix']}{result['url']}\n"
                    formatted += f"{template['content_prefix']}{result['content'][:content_length]}...\n"
                    formatted += f"{template['score_prefix']}{result['score']}\n\n"
                
                total_results += len(results)
            else:
                formatted += "No results found for this query.\n\n"
            
            formatted += "\n"
        
        # Add error summary if any
        if all_errors:
            formatted += "--- SEARCH ERRORS ---\n"
            for error in all_errors:
                formatted += f"• {error}\n"
            formatted += "\n"
        
        formatted += f"=== TOTAL: {total_results} results across {len(search_results_list)} queries ==="
        
        return formatted
    
    def format_followup_results_for_llm(self, search_results_list: list[Dict[str, Any]], reason: str, round_num: int) -> str:
        """Format follow-up search results with context about why the follow-up was needed"""
        if not search_results_list:
            return "No follow-up search results available."
        
        formatted = f"=== FOLLOW-UP SEARCH RESULTS (Round {round_num}) ===\n"
        formatted += f"Reason for follow-up: {reason}\n\n"
        
        total_results = 0
        all_errors = []
        
        for query_idx, search_data in enumerate(search_results_list, 1):
            if "error" in search_data:
                all_errors.append(f"Follow-up query {query_idx} ({search_data['query']}): {search_data['error']}")
                continue
            
            formatted += f"--- FOLLOW-UP QUERY {query_idx}: {search_data['query']} ---\n"
            
            if search_data.get("answer"):
                formatted += f"AI Summary: {search_data['answer']}\n\n"
            
            results = search_data.get("results", [])
            if results:
                formatted += f"Found {len(results)} additional results:\n\n"
                
                template = FORMATTING_CONFIG["search_result_template"]
                content_length = FORMATTING_CONFIG["followup_content_length"]
                
                for i, result in enumerate(results, 1):
                    result_num = total_results + i
                    formatted += f"F{result_num}. {result['title']}\n"
                    formatted += f"    URL: {result['url']}\n"
                    formatted += f"    Content: {result['content'][:content_length]}...\n"
                    formatted += f"    Relevance Score: {result['score']}\n\n"
                
                total_results += len(results)
            else:
                formatted += "No additional results found for this follow-up query.\n\n"
            
            formatted += "\n"
        
        # Add error summary if any
        if all_errors:
            formatted += "--- FOLLOW-UP SEARCH ERRORS ---\n"
            for error in all_errors:
                formatted += f"• {error}\n"
            formatted += "\n"
        
        formatted += f"=== FOLLOW-UP TOTAL: {total_results} additional results across {len(search_results_list)} follow-up queries ==="
        
        return formatted
