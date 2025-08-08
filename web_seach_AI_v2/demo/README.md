# Multi-Round AI Search Assistant Demo

## 🔍 Project Overview

A sophisticated demo showcasing an AI assistant with advanced multi-round web search capabilities. The assistant leverages LLM function calling to intelligently determine when to perform web searches, uses OpenRouter service with Gemini 2.5 Pro for enhanced reasoning capabilities, and integrates with Tavily's AI-optimized search API for comprehensive information gathering.

### ✨ Key Features

- **Intelligent Search Triggering**: AI automatically determines when web searches are necessary
- **Multi-Round Search Strategy**: Performs initial searches followed by intelligent follow-up queries
- **Multi-Query Coverage**: Uses multiple related queries for comprehensive topic coverage
- **Context Preservation**: Maintains conversation history across multiple interaction rounds
- **AI-Optimized Search**: Leverages Tavily's AI-focused search results for better data quality
- **Real-time Information**: Access to current events, latest developments, and up-to-date facts
- **Interactive Commands**: Built-in commands for history viewing, search summaries, and more

## 🏗️ Project Structure

```
demo/
├── README.md                 # This file - main project documentation
├── run_demo.py              # Main runner script (use this to start the demo)
├── requirements.txt         # Python dependencies
├── __pycache__/            # Python cache directory
├── 
├── src/                    # Source code directory
│   ├── demo.py             # Interactive demo interface
│   ├── search_assistant.py # Core AI assistant logic
│   └── web_search.py       # Tavily API integration
├── 
├── config/                 # Configuration files
│   ├── .env                # Environment variables (API keys)
│   ├── .env.example        # Example environment file
│   └── config.py           # Application configuration settings
├── 
├── tests/                  # Test files
│   ├── test_auth.py        # API authentication tests
│   ├── test_env.py         # Environment setup tests
│   ├── test_improved_multiround.py # Multi-round functionality tests
│   ├── test_multi_query.py # Multi-query search tests
│   ├── test_multiround_search.py   # Search round tests
│   └── test_search.py      # Basic search functionality tests
├── 
└── docs/                   # Documentation
    ├── BUG_FIXES.md        # Known issues and fixes
    ├── CONFIG_README.md    # Configuration documentation
    ├── FEATURES_SUMMARY.md # Feature overview
    ├── MULTI_QUERY_README.md        # Multi-query strategy docs
    ├── MULTI_ROUND_SEARCH_README.md # Multi-round search docs
    └── plan.md             # Original project plan
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenRouter API key (for Gemini 2.5 Pro access)
- Tavily API key (for web search functionality)

### Installation

1. **Clone or download the project to your local machine**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   
   Copy the example environment file:
   ```bash
   cp config/.env.example config/.env
   ```
   
   Edit `config/.env` and add your API keys:
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   TAVILY_API_KEY=your_tavily_api_key_here
   ```

4. **Run the demo:**
   ```bash
   python run_demo.py
   ```

### Getting API Keys

- **OpenRouter API Key**: Sign up at [openrouter.ai](https://openrouter.ai) and get your API key
- **Tavily API Key**: Register at [tavily.com](https://tavily.com) and obtain your API key

## 💬 Usage Examples

### Basic Usage
```
👤 You: What are the latest developments in AI?
🤖 Assistant: [Performs multi-round search with queries like:
- "latest AI developments 2025"
- "artificial intelligence breakthroughs 2025" 
- "AI industry news recent"
- "machine learning advancements 2025"]

👤 You: Tell me more about the specific company mentioned
🤖 Assistant: [Uses context from previous search, may perform additional targeted searches]
```

### Interactive Commands
- `history` - View conversation history
- `search_summary` - Show detailed search activity summary
- `clear` - Clear conversation history
- `help` - Show available commands
- `quit` or `exit` - Exit the application

### Example Questions That Trigger Multi-Round Searches
- "What's happening with electric vehicles lately?" (searches various EV topics)
- "Tell me about recent space exploration news" (covers different space agencies)
- "Current trends in renewable energy" (searches multiple energy sources)
- "Latest developments in quantum computing" (comprehensive quantum tech coverage)

## 🔧 Technical Architecture

### Core Components

1. **SearchAssistant (`src/search_assistant.py`)** 
   - Main assistant logic and conversation management
   - Integrates with OpenRouter API for LLM function calling
   - Handles multi-round search orchestration
   - Manages conversation history and context

2. **WebSearcher (`src/web_search.py`)** 
   - Tavily API integration for web searches
   - Formats search results for optimal LLM consumption
   - Handles multiple query execution and result aggregation

3. **Demo Interface (`src/demo.py`)** 
   - Interactive command-line interface
   - Provides user-friendly interaction with the assistant
   - Shows real-time search progress and statistics

4. **Configuration (`config/config.py`)** 
   - Centralized configuration management
   - API endpoints, model settings, and feature flags
   - Search behavior and prompt configurations

### Function Calling Schema

The assistant uses two main functions:

#### `web_search`
```json
{
  "name": "web_search",
  "parameters": {
    "queries": ["array of search queries"],
    "num_results_per_query": 5
  }
}
```

#### `search_followup` 
```json
{
  "name": "search_followup", 
  "parameters": {
    "followup_queries": ["array of follow-up queries"],
    "reason": "explanation for follow-up search",
    "num_results_per_query": 3
  }
}
```

### Multi-Round Search Flow

1. **User Query Analysis**: AI determines if web search is needed
2. **Initial Search**: Executes multiple related queries for broad coverage
3. **Result Analysis**: Evaluates results for gaps or inconsistencies
4. **Follow-up Decision**: Determines if additional searches would improve response
5. **Follow-up Search**: Performs targeted searches for specific clarifications
6. **Synthesis**: Combines all search results into comprehensive response

## ⚙️ Configuration

The system is highly configurable through `config/config.py`:

- **API Settings**: Model selection, endpoints, token limits
- **Search Behavior**: Number of queries, results per query, max search rounds
- **LLM Parameters**: Temperature, tool choice behavior, prompt templates
- **Feature Flags**: Enable/disable specific functionality

Key configuration sections:
- `API_CONFIG`: API endpoints and service settings
- `LLM_CONFIG`: Model parameters and behavior
- `SEARCH_CONFIG`: Search strategy and limits
- `PROMPT_CONFIG`: System prompts and templates
- `FUNCTION_SCHEMA_CONFIG`: Function calling parameters

## 🧪 Testing

The project includes comprehensive tests in the `tests/` directory:

```bash
# Run all tests
python -m pytest tests/

# Run specific test files
python tests/test_search.py
python tests/test_multiround_search.py
```

### Test Coverage
- API authentication and connectivity
- Environment variable validation
- Basic search functionality
- Multi-query search strategies
- Multi-round search behavior
- Error handling and edge cases

## 📚 Documentation

Detailed documentation is available in the `docs/` directory:

- **`FEATURES_SUMMARY.md`**: Comprehensive feature overview
- **`MULTI_ROUND_SEARCH_README.md`**: Deep dive into search strategies
- **`CONFIG_README.md`**: Configuration options and customization
- **`BUG_FIXES.md`**: Known issues and solutions
- **`plan.md`**: Original project architecture and goals

## 🛠️ Development

### Project Dependencies
- `openai>=1.0.0` - OpenRouter API integration
- `requests>=2.25.0` - HTTP client for web requests
- `python-dotenv>=1.0.0` - Environment variable management

### Code Structure
- **Modular Design**: Clear separation of concerns across components
- **Type Hints**: Full type annotation for better development experience
- **Error Handling**: Comprehensive exception handling and user feedback
- **Logging**: Detailed logging for debugging and monitoring
- **Configuration Driven**: Easily customizable behavior through config files

## 🔐 Security

- API keys stored securely in environment variables
- No hardcoded secrets in source code
- Environment file (.env) excluded from version control
- Input validation and sanitization for user queries

## 🚧 Known Issues & Limitations

- Maximum 3 search rounds per conversation to prevent excessive API usage
- Search results dependent on Tavily API availability and rate limits
- OpenRouter API costs apply for LLM usage
- Network connectivity required for all search functionality

## 🤝 Contributing

1. Fork the project
2. Create a feature branch
3. Make your changes with proper tests
4. Update documentation as needed
5. Submit a pull request

## 📄 License

This project is provided as-is for educational and demonstration purposes.

## 🙋‍♂️ Support

For issues, questions, or feature requests:
1. Check the `docs/BUG_FIXES.md` for known issues
2. Review the configuration documentation
3. Ensure API keys are properly configured
4. Check network connectivity and API service status

## 🌟 Future Enhancements

- Web interface option for browser-based interaction
- Result caching to reduce API calls
- Support for additional LLM models
- Conversation export functionality
- Integration with additional search providers
- Advanced analytics and search metrics
- Custom search domains and filters

---

**Happy searching! 🔍✨**
