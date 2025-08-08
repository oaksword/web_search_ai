# Web Search AI - Multi-Round AI Search System

A comprehensive AI-powered web search system that combines intelligent keyword generation, web search capabilities, and advanced language models to provide comprehensive answers to complex queries. This repository contains two implementations: a robust production system (v1) and an interactive demo assistant (v2).

## 🚀 Project Overview

This project showcases advanced AI search capabilities through two distinct implementations:

- **Version 1 (Production System)**: A comprehensive multi-round search engine with extensive logging, caching, and error handling
- **Version 2 (Interactive Demo)**: A conversational AI assistant with function calling and real-time search capabilities

## 📁 Repository Structure

```
web_search_ai/
├── README.md                     # This file - overall project documentation
├── web_seach_AI_v1/             # Production search engine implementation
│   ├── README.md                # Detailed v1 documentation
│   ├── requirements.txt         # v1 dependencies
│   ├── config/                  # Configuration and prompts
│   ├── src/                     # Core implementation
│   │   ├── main.py             # CLI entry point
│   │   ├── core/               # Search engine, LLM client, storage
│   │   ├── models/             # Data structures
│   │   ├── services/           # API integrations
│   │   └── utils/              # Utilities and logging
│   ├── examples/               # Usage examples
│   ├── scripts/                # Analysis tools
│   └── search_cache/           # Result storage
└── web_seach_AI_v2/            # Interactive demo implementation
    └── demo/
        ├── README.md           # Detailed v2 documentation
        ├── run_demo.py        # Interactive demo runner
        ├── requirements.txt    # v2 dependencies
        ├── config/            # Environment and settings
        ├── src/               # Demo implementation
        ├── tests/             # Comprehensive test suite
        └── docs/              # Detailed feature documentation
```

## 🌟 Key Features

### Common Features (Both Versions)
- **Multi-Round Search**: Performs iterative web searches with intelligent refinement
- **AI-Powered Analysis**: Uses advanced LLMs for keyword generation and result evaluation
- **Tavily Integration**: Leverages AI-optimized search API for high-quality results
- **OpenRouter Support**: Access to multiple LLM models through unified API
- **Robust Error Handling**: Comprehensive retry logic and graceful failure management

### Version 1 Specific Features
- **Production-Ready Architecture**: Modular design with clear separation of concerns
- **Extensive Logging**: Detailed request tracking and monitoring capabilities
- **Local Caching System**: Persistent storage for analysis and debugging
- **Configurable Models**: Support for different LLMs optimized for specific tasks
- **Command-Line Interface**: Direct CLI access for automation and scripting

### Version 2 Specific Features
- **Interactive Conversation**: Natural language interface with conversation history
- **Function Calling**: Intelligent search triggering through LLM function calls
- **Real-Time Progress**: Live search status and result streaming
- **Built-in Commands**: History viewing, search summaries, and system controls
- **Comprehensive Testing**: Full test suite with multiple scenarios

## 🛠️ Quick Start

### Prerequisites
- Python 3.8+ (v1 requires 3.9+)
- OpenRouter API key (for LLM access)
- Tavily API key (for web search)

### Choose Your Implementation

#### Option 1: Production System (v1)
```bash
cd web_seach_AI_v1
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python src/main.py "Your search query here"
```

#### Option 2: Interactive Demo (v2)
```bash
cd web_seach_AI_v2/demo
pip install -r requirements.txt
cp config/.env.example config/.env
# Edit config/.env with your API keys
python run_demo.py
```

### Environment Configuration

Both versions require the same API keys in their respective `.env` files:

```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

## 🔄 How It Works

### Multi-Round Search Process

1. **Query Analysis**: Initial user query is processed and optimized
2. **Keyword Generation**: AI generates targeted search keywords
3. **Primary Search**: Multiple web searches performed with generated keywords
4. **Result Evaluation**: Critic AI analyzes completeness and identifies gaps
5. **Follow-up Search**: Additional targeted searches based on analysis
6. **Synthesis**: Final response combining all search results
7. **Storage/Caching**: Results stored for future reference and analysis

### Architecture Comparison

| Aspect | Version 1 (Production) | Version 2 (Demo) |
|--------|------------------------|------------------|
| **Interface** | CLI/Programmatic | Interactive Chat |
| **Search Strategy** | Keyword-based multi-round | Function calling multi-query |
| **Models Used** | 3 specialized models | Gemini 2.5 Pro primary |
| **Caching** | Comprehensive file system | Session-based |
| **Logging** | Production-grade logs | Real-time progress |
| **Use Case** | Automation, batch processing | Research, exploration |

## 📊 Usage Examples

### Version 1 - Production System
```python
from src.core.search_engine import MultiRoundSearchEngine

engine = MultiRoundSearchEngine()
response = engine.handle_request("Latest AI developments in 2024")
print(response)
```

### Version 2 - Interactive Demo
```
👤 You: What are the latest developments in AI?
🤖 Assistant: I'll search for the latest AI developments using multiple queries...

[Performs searches with:]
- "latest AI developments 2025"
- "artificial intelligence breakthroughs 2025"
- "AI industry news recent"

[Provides comprehensive response with sources]
```

## 🧪 Testing

### Version 1 Testing
```bash
cd web_seach_AI_v1
pytest tests/
```

### Version 2 Testing
```bash
cd web_seach_AI_v2/demo
python -m pytest tests/
```

## 📚 Documentation

- **Version 1**: See `web_seach_AI_v1/README.md` for detailed production system documentation
- **Version 2**: See `web_seach_AI_v2/demo/README.md` and `docs/` folder for comprehensive demo documentation

## 🚨 API Requirements and Costs

### Required Services
- **OpenRouter**: Provides access to various LLM models (including GPT-4, Gemini, Claude)
- **Tavily**: AI-optimized web search API

### Cost Considerations
- OpenRouter charges per token based on the model used
- Tavily has usage-based pricing for search requests
- Both versions include configurable limits to control costs

## 🔐 Security Best Practices

- Store API keys in environment variables only
- Never commit `.env` files to version control
- Both `.env` files are git-ignored by default
- All API communications use HTTPS

## 🤝 Contributing

1. Choose the version you want to contribute to
2. Fork the repository
3. Create a feature branch: `git checkout -b feature-name`
4. Make changes and add appropriate tests
5. Update relevant documentation
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support and Troubleshooting

### Common Issues
1. **API Key Errors**: Verify keys are correctly set in the appropriate `.env` file
2. **Network Issues**: Check internet connection and API service status
3. **Model Errors**: Ensure sufficient API credits for chosen models

### Getting Help
1. Check the specific version's README for detailed documentation
2. Review the examples in each version
3. Check logs for detailed error information
4. Open an issue on GitHub with relevant details

## 🔮 Future Enhancements

### Planned Features
- [ ] Unified interface combining both versions
- [ ] Web UI for browser-based interaction  
- [ ] Support for additional search providers
- [ ] Advanced result filtering and ranking
- [ ] Multi-language search support
- [ ] Real-time search result streaming
- [ ] Custom prompt templates
- [ ] Result export to various formats

### Version-Specific Roadmaps
- **V1**: Focus on enterprise features, API scaling, advanced monitoring
- **V2**: Enhanced conversational capabilities, UI improvements, mobile support

---

**Choose Your Adventure**: 
- 🏭 **Production Use**: Start with Version 1 for robust, scalable search capabilities
- 🎮 **Interactive Exploration**: Try Version 2 for conversational AI search experience

Both implementations showcase the power of combining AI language models with intelligent web search for comprehensive information gathering and analysis.
