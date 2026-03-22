# Claude Code Learning Project

A Python project designed to explore and learn Claude Code features, including API integration, prompt engineering, and AI-powered applications.

## Overview

This project serves as a sandbox for experimenting with Claude's capabilities through the Anthropic API. It includes examples and templates for common use cases.

## Project Structure

```
claude-learning-project/
├── README.md
├── .gitignore
├── requirements.txt
├── .env.example
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── api_client.py
│   └── utils.py
├── examples/
│   ├── basic_chat.py
│   ├── function_calling.py
│   └── prompt_engineering.py
├── tests/
│   ├── __init__.py
│   └── test_api_client.py
└── docs/
    └── SETUP.md
```

## Features

- **API Integration**: Learn how to interact with the Anthropic Claude API
- **Prompt Engineering**: Explore effective prompting techniques
- **Function Calling**: Understand tool use and function calling patterns
- **Error Handling**: Implement robust error handling for API calls
- **Environment Configuration**: Secure credential management with .env files

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- An Anthropic API key (get one from [console.anthropic.com](https://console.anthropic.com))

## Installation

1. **Clone or download the project**
   ```bash
   cd claude-learning-project
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` and add your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=your_api_key_here
   ```

## Getting Started

### Run the Basic Example
```bash
python src/main.py
```

### Explore Examples
- **Basic Chat**: `python examples/basic_chat.py`
- **Function Calling**: `python examples/function_calling.py`
- **Prompt Engineering**: `python examples/prompt_engineering.py`

## Learning Path

1. **Start with basics**: Understand how to make API calls
2. **Explore messages**: Learn about the messages API and conversation structure
3. **Try function calling**: Implement tool use patterns
4. **Experiment with prompts**: Test different prompting strategies
5. **Build projects**: Create practical applications using Claude

## Key Concepts

### Messages API
The foundation of Claude interaction. Each message has a role (user/assistant) and content.

### Tokens
Claude processes text in tokens. Monitor token usage for API costs.

### Models
Different Claude models available with varying capabilities and costs.

### System Prompts
Guide Claude's behavior and personality through system messages.

### Function Calling
Enable Claude to call external functions and tools.

## Resources

- [Anthropic Documentation](https://docs.anthropic.com)
- [Claude API Guide](https://docs.anthropic.com/en/docs/build-with-claude/overview)
- [Prompt Engineering Guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [API Reference](https://docs.anthropic.com/en/api/overview)

## Running Tests

```bash
pytest tests/
```

## Common Issues

**Issue**: `ANTHROPIC_API_KEY not found`
**Solution**: Make sure your `.env` file is created and contains a valid API key

**Issue**: `ModuleNotFoundError: No module named 'anthropic'`
**Solution**: Ensure you've activated your virtual environment and run `pip install -r requirements.txt`

## Tips for Learning

- Read the official Anthropic documentation alongside experimenting
- Start with simple examples and gradually increase complexity
- Use the API playground at console.anthropic.com to test prompts
- Monitor your API usage and token consumption
- Create your own examples as you learn new features

## Next Steps

After mastering the basics:
- Integrate Claude into web applications
- Build chatbots with persistent memory
- Create automation scripts
- Implement RAG (Retrieval Augmented Generation)
- Explore multi-agent systems

## License

This project is for learning purposes. Feel free to modify and extend it.

## Contributing

Found improvements or new examples? Feel free to add them!

---

Happy learning! 🚀
