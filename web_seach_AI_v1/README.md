# Web Search AI

A multi-round AI-powered web search system that combines intelligent keyword generation, web search capabilities, and advanced language models to provide comprehensive answers to complex queries.

## 🚀 Features

- **Multi-Round Search**: Performs iterative web searches with intelligent refinement
- **AI-Powered Keywords**: Uses advanced LLMs to generate optimized search keywords
- **Critic Evaluation**: Analyzes search results to identify gaps and suggest improvements
- **Comprehensive Response**: Synthesizes final answers from multiple search rounds
- **Local Caching**: Stores search results locally for analysis and debugging
- **Extensive Logging**: Detailed logging and request tracking for monitoring
- **Configurable Models**: Support for multiple LLM providers via OpenRouter
- **Error Handling**: Robust retry logic and error management

## 🏗️ Architecture

The system follows a modular architecture with clear separation of concerns:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Query    │───▶│  Search Engine  │───▶│ Final Response  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────────┐
                    │    Multi-Round      │
                    │   Search Process    │
                    └─────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
  ┌──────────┐         ┌──────────┐         ┌──────────┐
  │ Keyword  │         │  Tavily  │         │  Critic  │
  │Generator │         │ Search   │         │ Service  │
  │   (LLM)  │         │ Service  │         │  (LLM)   │
  └──────────┘         └──────────┘         └──────────┘
```

### Core Components

- **Search Engine**: Main orchestrator for multi-round search process
- **LLM Client**: Generic client for language model interactions via OpenRouter
- **Tavily Service**: Web search API integration
- **Critic Service**: Evaluates search completeness and suggests improvements
- **Storage**: Local caching system for search results
- **Request Logger**: Comprehensive logging and monitoring

## 📋 Requirements

- Python 3.9+
- OpenRouter API key (for LLM access)
- Tavily API key (for web search)

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd web_search_ai
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

4. **Configure API keys** in `.env`:
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   TAVILY_API_KEY=your_tavily_api_key_here
   ```

## 🚀 Quick Start

### Basic Usage

```python
from src.core.search_engine import MultiRoundSearchEngine

# Initialize the search engine
search_engine = MultiRoundSearchEngine()

# Process a query
response = search_engine.handle_request("Latest AI developments in 2024")
print(response)
```

### Command Line Usage

```bash
python src/main.py "Your search query here"
```

### Example Output

```
Final Response:
Based on the latest search results, here are the key AI developments in 2024:
1. OpenAI released GPT-4 Turbo with enhanced capabilities...
2. Google announced Gemini Pro with multimodal features...
3. Anthropic launched Claude 3 with improved reasoning...

Sources:
- https://openai.com/blog/gpt-4-turbo-announcement
- https://blog.google/technology/ai/gemini-pro-launch
- https://www.anthropic.com/claude-3-release
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENROUTER_API_KEY` | OpenRouter API key | Required |
| `TAVILY_API_KEY` | Tavily search API key | Required |
| `KEYWORD_MODEL` | Model for keyword generation | `qwen/qwen-2.5-14b-instruct` |
| `CRITIC_MODEL` | Model for result evaluation | `google/gemini-flash-1.5` |
| `FINAL_MODEL` | Model for final response | `openai/gpt-4o-mini` |
| `MAX_SEARCH_RESULTS` | Maximum results per search | `10` |
| `SEARCH_CACHE_DIR` | Cache directory path | `./search_cache` |
| `LOG_LEVEL` | Logging level | `INFO` |

### Model Configuration

The system uses three different LLMs optimized for specific tasks:

- **Keyword Generator**: Fast, efficient model for generating search keywords
- **Critic Model**: Lightweight model for evaluating search completeness
- **Final Model**: High-quality model for generating comprehensive responses

## 📁 Project Structure

```
web_search_ai/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .env.example             # Environment template
├── .gitignore               # Git ignore rules
├── config/
│   ├── config.py            # Main configuration
│   └── prompts.py           # LLM prompt templates
├── src/
│   ├── main.py              # Main entry point
│   ├── core/
│   │   ├── search_engine.py # Multi-round search orchestrator
│   │   ├── llm_client.py    # LLM interaction client
│   │   └── storage.py       # Local storage management
│   ├── models/
│   │   ├── request.py       # Request data structures
│   │   ├── search_result.py # Search result models
│   │   └── response.py      # Response data structures
│   ├── services/
│   │   ├── openrouter_service.py # OpenRouter API client
│   │   ├── tavily_service.py     # Tavily search client
│   │   └── critic_service.py     # Result evaluation logic
│   └── utils/
│       ├── logger.py        # Logging utilities
│       ├── validators.py    # Input validation
│       ├── exceptions.py    # Custom exceptions
│       └── request_logger.py # Request tracking
├── search_cache/            # Local result storage
├── examples/
│   ├── basic_usage.py       # Simple usage examples
│   └── advanced_usage.py    # Advanced features demo
└── scripts/
    └── view_logs.py         # Log analysis tools
```

## 🔄 How It Works

1. **Initial Keywords**: User query is processed by an LLM to generate optimized search keywords
2. **First Search**: Keywords are used to perform web search via Tavily API
3. **Critic Evaluation**: A critic LLM analyzes results to identify information gaps
4. **Refined Keywords**: New keywords are generated based on critic feedback
5. **Second Search**: Additional web search is performed with refined keywords
6. **Synthesis**: Final LLM combines all results to generate comprehensive response
7. **Caching**: All search results are cached locally for analysis and debugging

## 📚 Examples

### Basic Search

```python
from src.core.search_engine import MultiRoundSearchEngine

engine = MultiRoundSearchEngine()
result = engine.handle_request("Climate change effects on agriculture")
```

### Advanced Usage with Analysis

```python
from src.core.search_engine import MultiRoundSearchEngine
from src.models.response import FinalResponse

engine = MultiRoundSearchEngine()
response = engine.process_request("AI job market trends 2024")

# Analyze results
print(f"Total sources: {len(response.get_sources())}")
print(f"Search rounds: {len(response.search_rounds)}")
```

### Viewing Cached Results

```python
from src.core.storage import SearchResultStorage

storage = SearchResultStorage()
recent_files = storage.get_recent_files(5)
for file_path in recent_files:
    print(f"Cached result: {file_path.name}")
```

## 🧪 Testing

Run the test suite:

```bash
pytest tests/
```

Run specific tests:

```bash
pytest tests/unit/test_search_engine.py
pytest tests/integration/test_full_workflow.py
```

## 📊 Monitoring and Logging

The system provides comprehensive logging:

- **Application Logs**: General system operation (`web_search_ai.log`)
- **Request Logs**: Detailed API call tracking (`search_cache/request_logs/`)
- **Search Cache**: Complete search result storage (`search_cache/`)

View logs with the built-in script:

```bash
python scripts/view_logs.py
```

## 🚨 Error Handling

The system includes robust error handling:

- **API Failures**: Automatic retry with exponential backoff
- **Rate Limits**: Intelligent request throttling
- **Invalid Responses**: Graceful fallback and error reporting
- **Network Issues**: Connection timeout and retry logic

## 🔒 API Keys and Security

- Store API keys securely in `.env` file (never commit to version control)
- Use environment variables for configuration
- API keys are validated on startup
- All API communication uses HTTPS

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make changes and add tests
4. Run tests: `pytest`
5. Commit changes: `git commit -am 'Add feature'`
6. Push to branch: `git push origin feature-name`
7. Submit pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:

1. Check the [examples](examples/) directory
2. Review the [configuration](config/) documentation
3. Check logs for error details
4. Open an issue on GitHub

## 🔮 Future Enhancements

- [ ] Support for additional search providers
- [ ] Web UI for interactive search
- [ ] Integration with more LLM providers
- [ ] Advanced result filtering and ranking
- [ ] Multi-language search support
- [ ] Real-time search result streaming
- [ ] Custom prompt templates
- [ ] Result export to various formats

---

**Note**: This project requires valid API keys for OpenRouter and Tavily services. Please ensure you have appropriate API quotas for your intended usage.
