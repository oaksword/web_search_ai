import os
import json
from typing import List, Dict, Any, Optional
from openai import OpenAI
from dotenv import load_dotenv
from web_search import WebSearcher
from datetime import datetime
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from config import (API_CONFIG, SEARCH_CONFIG, LLM_CONFIG, PROMPT_CONFIG, 
                   FUNCTION_SCHEMA_CONFIG, FEATURE_FLAGS)

# Load environment variables from config directory
config_dir = os.path.join(os.path.dirname(__file__), '..', 'config')
load_dotenv(os.path.join(config_dir, '.env'), override=True)

class SearchAssistant:
    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise ValueError("OPENROUTER_API_KEY environment variable is required")
        
        self.client = OpenAI(
            base_url=API_CONFIG["openrouter_base_url"],
            api_key=api_key
        )
        
        self.web_searcher = WebSearcher()
        self.conversation_history: List[Dict[str, Any]] = []
        self.model = LLM_CONFIG["model"]
        
        # Multi-round search configuration
        self.max_search_rounds = SEARCH_CONFIG["max_search_rounds"]
        self.current_search_round = 0
        self.search_context: List[Dict[str, Any]] = []  # Store search history for context
        
        self.function_schemas = [
            {
                "type": "function",
                "function": {
                    "name": "web_search",
                    "description": FUNCTION_SCHEMA_CONFIG["function_descriptions"]["web_search"],
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "queries": {
                                "type": "array",
                                "items": {
                                    "type": "string"
                                },
                                "description": "Array of search queries to find relevant current information. Use multiple related queries to get comprehensive coverage of the topic.",
                                "minItems": FUNCTION_SCHEMA_CONFIG["web_search_min_queries"],
                                "maxItems": FUNCTION_SCHEMA_CONFIG["web_search_max_queries"]
                            },
                            "num_results_per_query": {
                                "type": "integer",
                                "description": f"Number of search results to return per query (default: {FUNCTION_SCHEMA_CONFIG['web_search_default_results']})",
                                "default": FUNCTION_SCHEMA_CONFIG["web_search_default_results"]
                            }
                        },
                        "required": ["queries"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "search_followup",
                    "description": FUNCTION_SCHEMA_CONFIG["function_descriptions"]["search_followup"],
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "followup_queries": {
                                "type": "array",
                                "items": {
                                    "type": "string"
                                },
                                "description": "Array of follow-up search queries based on previous results. Focus on specific gaps, clarifications, or deeper aspects that need investigation.",
                                "minItems": FUNCTION_SCHEMA_CONFIG["followup_min_queries"],
                                "maxItems": FUNCTION_SCHEMA_CONFIG["followup_max_queries"]
                            },
                            "reason": {
                                "type": "string",
                                "description": "Brief explanation of why these follow-up searches are needed (e.g., 'Need more recent data', 'Clarify conflicting information', 'Get specific details on X')"
                            },
                            "num_results_per_query": {
                                "type": "integer",
                                "description": f"Number of search results to return per follow-up query (default: {FUNCTION_SCHEMA_CONFIG['followup_default_results']})",
                                "default": FUNCTION_SCHEMA_CONFIG["followup_default_results"]
                            }
                        },
                        "required": ["followup_queries", "reason"]
                    }
                }
            }
        ]
    
    def _add_to_history(self, role: str, content: str, tool_calls: Optional[List] = None, tool_call_id: Optional[str] = None):
        message = {"role": role, "content": content}
        if tool_calls:
            message["tool_calls"] = tool_calls
        if tool_call_id:
            message["tool_call_id"] = tool_call_id
        self.conversation_history.append(message)
    
    def _execute_function_call(self, function_call: Dict[str, Any]) -> str:
        function_name = function_call.get("name")
        
        if function_name == "web_search":
            try:
                arguments = json.loads(function_call.get("arguments", "{}"))
                queries = arguments.get("queries", [])
                num_results_per_query = arguments.get("num_results_per_query", SEARCH_CONFIG["results_per_query_initial"])
                
                if not queries:
                    return "Error: No search queries provided"
                
                self.current_search_round += 1
                print(f"🔍 [Round {self.current_search_round}] Executing web search with {len(queries)} queries: {', '.join(queries)}")
                
                all_results = []
                for i, query in enumerate(queries, 1):
                    print(f"  📝 Query {i}/{len(queries)}: {query}")
                    search_results = self.web_searcher.search(query, num_results_per_query)
                    all_results.append(search_results)
                
                # Store search context for potential follow-up rounds
                search_context_entry = {
                    "round": self.current_search_round,
                    "function": "web_search",
                    "queries": queries,
                    "results_count": sum(len(r.get("results", [])) for r in all_results),
                    "timestamp": "now"  # Could use actual timestamp if needed
                }
                self.search_context.append(search_context_entry)
                
                # Combine and format all results
                formatted_results = self.web_searcher.format_multiple_results_for_llm(all_results)
                
                return formatted_results
                
            except Exception as e:
                return f"Error executing web search: {str(e)}"
        
        elif function_name == "search_followup":
            try:
                arguments = json.loads(function_call.get("arguments", "{}"))
                followup_queries = arguments.get("followup_queries", [])
                reason = arguments.get("reason", "No reason provided")
                num_results_per_query = arguments.get("num_results_per_query", SEARCH_CONFIG["results_per_query_followup"])
                
                if not followup_queries:
                    return "Error: No follow-up queries provided"
                
                if self.current_search_round >= self.max_search_rounds:
                    return f"Maximum search rounds ({self.max_search_rounds}) reached. Cannot perform more follow-up searches."
                
                self.current_search_round += 1
                print(f"🔎 [Round {self.current_search_round}] Follow-up search: {reason}")
                print(f"    Queries: {', '.join(followup_queries)}")
                
                all_results = []
                for i, query in enumerate(followup_queries, 1):
                    print(f"  🔍 Follow-up {i}/{len(followup_queries)}: {query}")
                    search_results = self.web_searcher.search(query, num_results_per_query)
                    all_results.append(search_results)
                
                # Store follow-up search context
                search_context_entry = {
                    "round": self.current_search_round,
                    "function": "search_followup",
                    "reason": reason,
                    "queries": followup_queries,
                    "results_count": sum(len(r.get("results", [])) for r in all_results),
                    "timestamp": "now"
                }
                self.search_context.append(search_context_entry)
                
                # Format results with follow-up context
                formatted_results = self.web_searcher.format_followup_results_for_llm(
                    all_results, reason, self.current_search_round
                )
                
                return formatted_results
                
            except Exception as e:
                return f"Error executing follow-up search: {str(e)}"
        
        return f"Unknown function: {function_name}"
    
    def _prepare_messages_for_api(self) -> List[Dict[str, Any]]:
        # Get current date for the system prompt
        current_date = datetime.now().strftime(PROMPT_CONFIG["date_format"])
        current_year = datetime.now().year
        
        messages = [
            {
                "role": "system",
                "content": f"""You are a helpful AI assistant with access to advanced multi-round web search capabilities. 

CURRENT DATE: {current_date} - When users ask for "latest" or "recent" information, prioritize {current_year} data and use the current year ({current_year}) in search queries.

IMPORTANT: You MUST use the web_search function when users ask about:
- Current events, recent news, or latest developments
- Real-time information (weather, stock prices, etc.)
- Recent changes or updates to anything
- Information that might have changed since your training data
- Specific facts that require verification with current sources
- Any question that includes words like "latest", "recent", "current", "today", "now", etc.

MULTI-QUERY STRATEGY: When searching, use multiple related queries to get comprehensive coverage:
- Break complex topics into specific aspects
- Use different phrasings and keywords
- Include variations (synonyms, different perspectives)
- Search for both broad and specific terms

MULTI-ROUND SEARCH STRATEGY: You have access to follow-up searches and SHOULD USE THEM when initial results need clarification or deeper investigation:
1. Start with web_search for initial broad coverage
2. ALWAYS analyze the results for gaps, inconsistencies, or areas needing more detail
3. ACTIVELY consider using search_followup for specific clarifications or deeper investigation
4. Maximum 3 search rounds total per conversation

You SHOULD use search_followup when:
- Initial results have conflicting information that needs clarification
- You need more recent or specific data on a particular aspect
- Results mention something important but lack sufficient detail
- You need to verify or cross-reference important claims
- The initial search missed key aspects of the topic
- Results seem incomplete or you can provide more comprehensive information with additional searches
- The user asked for "comprehensive" or "detailed" information
- There are multiple aspects to the topic that could benefit from specialized searches

ERR ON THE SIDE OF DOING FOLLOW-UP SEARCHES rather than stopping after the first round. Most complex queries will benefit from follow-up searches.

Examples of effective multi-query searches:
- For "latest AI news": ["latest AI news 2025", "artificial intelligence breakthroughs 2025", "AI industry updates", "machine learning developments 2025"]
- For "space exploration": ["recent space missions 2025", "NASA latest updates", "SpaceX developments 2025", "space technology breakthroughs"]
- For "stock market trends": ["stock market today", "market volatility 2025", "investment trends 2025", "economic indicators current"]

Always search first with multiple relevant queries, then analyze if follow-up searches would improve your response quality."""
            }
        ]
        
        for msg in self.conversation_history:
            api_msg = {"role": msg["role"], "content": msg["content"]}
            if "tool_calls" in msg:
                api_msg["tool_calls"] = msg["tool_calls"]
            if "tool_call_id" in msg:
                api_msg["tool_call_id"] = msg["tool_call_id"]
            messages.append(api_msg)
        
        return messages
    
    def chat(self, user_input: str) -> str:
        # Reset search context for new conversation turn
        self.current_search_round = 0
        self.search_context.clear()
        
        self._add_to_history("user", user_input)
        
        # Multi-round search loop
        while self.current_search_round < self.max_search_rounds:
            messages = self._prepare_messages_for_api()
            
            try:
                print(f"🤖 [Round {self.current_search_round + 1}] Sending request to {self.model}...")
                
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    tools=self.function_schemas,
                    tool_choice=LLM_CONFIG["tool_choice"],
                    temperature=LLM_CONFIG["temperature"],
                    max_tokens=LLM_CONFIG["max_tokens_regular"]
                )
                
                message = response.choices[0].message
                print(f"📝 Response received. Tool calls: {bool(message.tool_calls)}")
                
                if message.tool_calls:
                    tool_call = message.tool_calls[0]
                    function_name = tool_call.function.name
                    print(f"🔧 Tool call detected: {function_name}")
                    
                    self._add_to_history("assistant", message.content or "", tool_calls=message.tool_calls)
                    
                    function_result = self._execute_function_call({
                        "name": function_name,
                        "arguments": tool_call.function.arguments
                    })
                    
                    self._add_to_history("tool", function_result, tool_call_id=tool_call.id)
                    
                    # Only break if we've reached the maximum search rounds
                    # This allows the LLM to decide whether to do follow-up searches after initial web_search
                    if self.current_search_round >= self.max_search_rounds:
                        # We've reached the max rounds, prepare final response
                        break
                    
                    # Continue the loop to allow for potential follow-up searches
                    # The LLM will decide in the next iteration whether to do search_followup or give final response
                    continue
                
                else:
                    # No tool calls made, this is the final response
                    print("ℹ️ No tool calls made")
                    self._add_to_history("assistant", message.content)
                    return message.content
                    
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                print(f"❌ Error occurred: {error_msg}")
                self._add_to_history("assistant", error_msg)
                return error_msg
        
        # Generate final response based on all search results
        messages = self._prepare_messages_for_api()
        
        try:
            print(f"🔄 Generating final response with {len(self.search_context)} search rounds...")
            final_response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=LLM_CONFIG["temperature"],
                max_tokens=LLM_CONFIG["max_tokens_final"]
            )
            
            final_content = final_response.choices[0].message.content
            self._add_to_history("assistant", final_content)
            
            # Print search summary
            if self.search_context:
                print(f"📈 Search Summary: {len(self.search_context)} rounds completed")
                for ctx in self.search_context:
                    print(f"   Round {ctx['round']}: {ctx['function']} - {ctx['results_count']} results")
            
            return final_content
            
        except Exception as e:
            error_msg = f"Error generating final response: {str(e)}"
            print(f"❌ {error_msg}")
            self._add_to_history("assistant", error_msg)
            return error_msg
    
    def get_conversation_history(self) -> List[Dict[str, Any]]:
        return self.conversation_history.copy()
    
    def clear_history(self):
        self.conversation_history.clear()
        self.current_search_round = 0
        self.search_context.clear()
    
    def get_last_search_info(self) -> Optional[Dict[str, Any]]:
        for msg in reversed(self.conversation_history):
            if msg.get("role") == "tool":
                return {
                    "result": msg.get("content"),
                    "tool_call_id": msg.get("tool_call_id")
                }
        return None
    
    def get_search_context(self) -> List[Dict[str, Any]]:
        """Get the search context for the current conversation turn"""
        return self.search_context.copy()
    
    def get_search_summary(self) -> Dict[str, Any]:
        """Get a summary of search activity for the current conversation"""
        if not self.search_context:
            return {"total_rounds": 0, "total_queries": 0, "total_results": 0}
        
        total_queries = sum(len(ctx.get("queries", [])) for ctx in self.search_context)
        total_results = sum(ctx.get("results_count", 0) for ctx in self.search_context)
        
        return {
            "total_rounds": len(self.search_context),
            "total_queries": total_queries,
            "total_results": total_results,
            "rounds_detail": [
                {
                    "round": ctx["round"],
                    "type": ctx["function"],
                    "queries_count": len(ctx.get("queries", [])),
                    "results_count": ctx.get("results_count", 0),
                    "reason": ctx.get("reason", "Initial search")
                }
                for ctx in self.search_context
            ]
        }
