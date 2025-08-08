"""Prompt templates for LLM interactions."""


class Prompts:
    """Collection of prompt templates for different LLM tasks."""
    
    KEYWORD_GENERATION = """Convert this user request into a list of relevant search keywords that will help find comprehensive information to answer their question.

User request: {request}

Focus on the core concepts, entities, and topics that need to be researched. Include both specific terms and broader categories that might contain relevant information.

Output format: Provide keywords as a comma-separated string (e.g., "keyword1, keyword2, keyword3")

Keywords:"""

    KEYWORD_GENERATION_FROM_CRITIQUE = """Based on this critique identifying gaps in search results, generate new or refined keywords to find the missing information.

Critique: {critique}

Generate keywords that specifically target the identified gaps and missing information. Focus on terms that are likely to uncover the information that was noted as lacking.

Output format: Provide keywords as a comma-separated string (e.g., "keyword1, keyword2, keyword3")

Keywords:"""

    CRITIC_EVALUATION = """Review this user request and the search results obtained so far. Identify any crucial information that is still missing or gaps that need to be filled with additional searches.

User request: {request}

Search results summary:
{results}

Analyze whether the current search results provide sufficient information to comprehensively answer the user's request. Consider:
1. Are there key aspects of the question that remain unanswered?
2. Are there important details, recent developments, or specific data points missing?
3. Would additional searches on related topics provide valuable context?
4. Are there different perspectives or sources that should be consulted?

If significant gaps exist, suggest specific directions for further search (new topics, angles, or types of information to look for). If the current results are comprehensive, indicate that no further search is needed.

Response:"""

    FINAL_SYNTHESIS = """Based on the user's request and the comprehensive search results from multiple rounds of searching, provide a thorough and accurate response.

User request: {request}

Search results from all rounds:
{combined_results}

Instructions:
1. Synthesize the information from all search results to create a comprehensive answer
2. Ensure accuracy by cross-referencing information from multiple sources
3. Include specific details, data points, and examples where relevant
4. Organize the response logically and clearly
5. If there are conflicting pieces of information, note the discrepancies
6. Cite or reference key sources when possible
7. If certain aspects of the request cannot be fully answered, acknowledge this

Response:"""

    @classmethod
    def format_keyword_prompt(cls, request: str) -> str:
        """Format the keyword generation prompt."""
        return cls.KEYWORD_GENERATION.format(request=request)

    @classmethod
    def format_keyword_from_critique_prompt(cls, critique: str) -> str:
        """Format the keyword generation from critique prompt."""
        return cls.KEYWORD_GENERATION_FROM_CRITIQUE.format(critique=critique)

    @classmethod
    def format_critic_prompt(cls, request: str, results: str) -> str:
        """Format the critic evaluation prompt."""
        return cls.CRITIC_EVALUATION.format(request=request, results=results)

    @classmethod
    def format_synthesis_prompt(cls, request: str, combined_results: str) -> str:
        """Format the final synthesis prompt."""
        return cls.FINAL_SYNTHESIS.format(request=request, combined_results=combined_results)
