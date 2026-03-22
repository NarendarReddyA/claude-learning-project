"""
Utility functions for the Claude Learning Project
"""

import os
from dotenv import load_dotenv


def load_environment():
    """
    Load environment variables from .env file.

    Returns:
        bool: True if .env file was loaded, False otherwise
    """
    env_path = ".env"
    if os.path.exists(env_path):
        load_dotenv(env_path)
        return True
    return False


def get_api_key():
    """
    Get the Anthropic API key from environment variables.

    Returns:
        str: The API key
        
    Raises:
        ValueError: If API key is not set
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError(
            "ANTHROPIC_API_KEY not found in environment. "
            "Please set it in your .env file or as an environment variable."
        )
    return api_key


def get_model():
    """
    Get the Claude model from environment variables.

    Returns:
        str: The model name, defaults to claude-3-5-sonnet-20241022
    """
    return os.getenv("CLAUDE_MODEL", "claude-3-5-sonnet-20241022")


def format_conversation(history):
    """
    Format conversation history for display.

    Args:
        history (list): Conversation history from ClaudeAPIClient

    Returns:
        str: Formatted conversation
    """
    formatted = ""
    for message in history:
        role = message["role"].upper()
        content = message["content"]
        formatted += f"{role}:\n{content}\n\n"
    return formatted
