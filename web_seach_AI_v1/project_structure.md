# Web Search AI - Project Structure

## Directory Structure

```
web_search_AI/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── setup.py
├── config/
│   ├── __init__.py
│   ├── config.py
│   └── prompts.py
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── search_engine.py
│   │   ├── llm_client.py
│   │   └── storage.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── request.py
│   │   ├── search_result.py
│   │   └── response.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── openrouter_service.py
│   │   ├── tavily_service.py
│   │   └── critic_service.py
│   └── utils/
│       ├── __init__.py
│       ├── logger.py
│       ├── validators.py
│       └── exceptions.py
├── search_cache/
│   └── .gitkeep
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_search_engine.py
│   │   ├── test_llm_client.py
│   │   ├── test_openrouter_service.py
│   │   ├── test_tavily_service.py
│   │   └── test_storage.py
│   ├── integration/
│   │   ├── __init__.py
│   │   └── test_full_workflow.py
│   └── fixtures/
│       ├── sample_requests.json
│       ├── mock_search_results.json
│       └── mock_api_responses.json
├── docs/
│   ├── api_reference.md
│   ├── usage_guide.md
│   └── architecture.md
├── scripts/
│   ├── setup_env.sh
│   └── run_tests.sh
└── examples/
    ├── basic_usage.py
    └── advanced_usage.py
```

## File Descriptions

### Root Level Files
- **README.md**: Project overview, setup instructions, and usage examples
- **requirements.txt**: Python dependencies
- **.env.example**: Template for environment variables (API keys)
- **.gitignore**: Git ignore patterns
- **setup.py**: Package installation configuration

### Configuration (`config/`)
- **config.py**: Main configuration settings (API endpoints, model names, limits)
- **prompts.py**: All LLM prompts templates for easy customization

### Source Code (`src/`)

#### Main Entry Point
- **main.py**: Main orchestration script implementing `process_request()`

#### Core Components (`src/core/`)
- **search_engine.py**: Main multi-round search orchestrator
- **llm_client.py**: Generic LLM client for OpenRouter interactions
- **storage.py**: Local storage management for search results

#### Data Models (`src/models/`)
- **request.py**: User request data structure
- **search_result.py**: Search result data structures
- **response.py**: Final response data structure

#### Services (`src/services/`)
- **openrouter_service.py**: OpenRouter API client and LLM interactions
- **tavily_service.py**: Tavily search API client
- **critic_service.py**: Critique evaluation logic

#### Utilities (`src/utils/`)
- **logger.py**: Logging configuration and utilities
- **validators.py**: Input/output validation functions
- **exceptions.py**: Custom exception classes

### Storage (`search_cache/`)
- Directory for storing search results from each round

### Testing (`tests/`)
- **conftest.py**: Pytest configuration and fixtures
- **unit/**: Unit tests for individual components
- **integration/**: End-to-end workflow tests
- **fixtures/**: Test data and mock responses

### Documentation (`docs/`)
- **api_reference.md**: API documentation
- **usage_guide.md**: User guide and examples
- **architecture.md**: System architecture documentation

### Scripts (`scripts/`)
- **setup_env.sh**: Environment setup script
- **run_tests.sh**: Test execution script

### Examples (`examples/`)
- **basic_usage.py**: Simple usage example
- **advanced_usage.py**: Advanced features demonstration

## Key Design Principles

1. **Modular Architecture**: Clear separation of concerns with dedicated modules for each functionality
2. **Configuration-Driven**: Easy customization through configuration files
3. **Error Handling**: Comprehensive error handling and logging
4. **Testability**: Extensive test coverage with mocked dependencies
5. **Extensibility**: Easy to add new LLM providers or search engines
6. **Storage Management**: Organized local storage for search results
7. **Documentation**: Comprehensive documentation for users and developers

## Implementation Priority

1. Core data models and configuration
2. API service clients (OpenRouter, Tavily)
3. Storage management
4. Main search engine orchestrator
5. Error handling and validation
6. Testing framework
7. Documentation and examples
