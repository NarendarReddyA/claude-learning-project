"""
API Client module for interacting with Anthropic's Claude API
"""

import os
from anthropic import Anthropic


class ClaudeAPIClient:
    """
    A wrapper class for interacting with the Anthropic Claude API.
    Handles authentication, API calls, and conversation management.
    """

    def __init__(self, api_key=None, model="claude-3-5-sonnet-20241022"):
        """
        Initialize the Claude API client.

        Args:
            api_key (str, optional): Anthropic API key. Defaults to ANTHROPIC_API_KEY env var.
            model (str): Claude model to use. Defaults to claude-3-5-sonnet-20241022.
        """
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY not found. "
                "Set it as an environment variable or pass it as an argument."
            )

        self.model = model
        self.client = Anthropic(api_key=self.api_key)
        self.conversation_history = []

    def send_message(self, user_message, system_prompt=None):
        """
        Send a message to Claude and get a response.

        Args:
            user_message (str): The user's message
            system_prompt (str, optional): System prompt to guide Claude's behavior

        Returns:
            str: Claude's response
        """
        # Add user message to history
        self.conversation_history.append({"role": "user", "content": user_message})

        # Prepare messages
        messages = self.conversation_history.copy()

        # Build request kwargs
        kwargs = {
            "model": self.model,
            "max_tokens": 1024,
            "messages": messages,
        }

        # Add system prompt if provided
        if system_prompt:
            kwargs["system"] = system_prompt

        # Get response from Claude
        response = self.client.messages.create(**kwargs)

        # Extract response text
        assistant_message = response.content[0].text

        # Add assistant response to history
        self.conversation_history.append(
            {"role": "assistant", "content": assistant_message}
        )

        return assistant_message

    def clear_history(self):
        """Clear the conversation history."""
        self.conversation_history = []

    def get_history(self):
        """Get the current conversation history."""
        return self.conversation_history
