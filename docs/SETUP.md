# Setup Guide

This guide walks you through setting up the Claude Learning Project on your system.

## Prerequisites

Before you begin, make sure you have:
- Python 3.8 or higher installed
- pip (comes with Python)
- A terminal/command prompt
- An Anthropic API key (from [console.anthropic.com](https://console.anthropic.com))

## Step 1: Verify Python Installation

Open your terminal and run:

```bash
python --version
```

You should see Python 3.8 or higher.

## Step 2: Navigate to Project Directory

```bash
cd C:\Users\hp\repo\source\claude-learning-project
```

Or use the Windows path with backslashes if using Command Prompt:

```cmd
cd C:\Users\hp\repo\source\claude-learning-project
```

## Step 3: Create Virtual Environment

Creating a virtual environment isolates your project dependencies:

### Windows (Command Prompt):
```cmd
python -m venv venv
```

### Windows (PowerShell):
```powershell
python -m venv venv
```

### macOS/Linux:
```bash
python3 -m venv venv
```

## Step 4: Activate Virtual Environment

### Windows (Command Prompt):
```cmd
venv\Scripts\activate
```

### Windows (PowerShell):
```powershell
.\venv\Scripts\Activate.ps1
```

### macOS/Linux:
```bash
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal prompt after activation.

## Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- **anthropic**: The official Anthropic Python SDK
- **python-dotenv**: For managing environment variables
- **requests**: HTTP library
- **pytest**: Testing framework
- **black**: Code formatter
- **pylint**: Code linter

## Step 6: Set Up Environment Variables

Copy the example .env file:

```bash
cp .env.example .env
```

Or on Windows:
```cmd
copy .env.example .env
```

Open `.env` in your favorite text editor and add your API key:

```
ANTHROPIC_API_KEY=your_actual_api_key_here
CLAUDE_MODEL=claude-3-5-sonnet-20241022
API_TIMEOUT=30
DEBUG=False
```

### Getting Your API Key

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Sign in or create an account
3. Navigate to API Keys
4. Create a new API key
5. Copy it and paste into your `.env` file

## Step 7: Verify Setup

Run the main script to verify everything works:

```bash
python src/main.py
```

You should see output from Claude if everything is set up correctly.

## Running Examples

### Basic Chat Example
```bash
python examples/basic_chat.py
```

### Function Calling Example
```bash
python examples/function_calling.py
```

### Prompt Engineering Example
```bash
python examples/prompt_engineering.py
```

## Running Tests

To run the unit tests:

```bash
pytest tests/
```

To run with verbose output:

```bash
pytest tests/ -v
```

## Project Structure After Setup

```
claude-learning-project/
├── venv/                    # Virtual environment (created)
├── README.md
├── .gitignore
├── .env                     # Created from .env.example
├── requirements.txt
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

## Troubleshooting

### Issue: "ANTHROPIC_API_KEY not found"
**Solution**: Make sure your `.env` file is in the project root and contains a valid API key.

### Issue: "ModuleNotFoundError: No module named 'anthropic'"
**Solution**: 
1. Ensure your virtual environment is activated (you should see `(venv)` in your prompt)
2. Run `pip install -r requirements.txt` again

### Issue: "ModuleNotFoundError: No module named 'dotenv'"
**Solution**: Run `pip install python-dotenv`

### Issue: Python not found
**Solution**: 
1. Make sure Python is installed
2. On Windows, you might need to use `python3` instead of `python`
3. Check your PATH environment variable

### Issue: Permission denied on activation script (Windows PowerShell)
**Solution**: Run PowerShell as Administrator, or adjust execution policy:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Deactivating Virtual Environment

When you're done working on the project:

```bash
deactivate
```

## Next Steps

1. Read through the `README.md` for project overview
2. Check out the examples in the `examples/` directory
3. Review the Anthropic documentation at [docs.anthropic.com](https://docs.anthropic.com)
4. Modify the examples and experiment with different prompts
5. Create your own scripts based on what you learn

## Additional Resources

- [Anthropic Documentation](https://docs.anthropic.com)
- [Claude API Guide](https://docs.anthropic.com/en/docs/build-with-claude/overview)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)
- [Git and GitHub](https://github.com/git-tips/tips)

---

Happy learning! If you have any issues, refer back to this guide or check the official documentation.
