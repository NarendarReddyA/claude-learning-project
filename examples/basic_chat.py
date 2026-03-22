"""
Example: Basic Chat with Claude
Demonstrates simple message interactions with Claude
"""

from src.api_client import ClaudeAPIClient
from src.utils import load_environment, get_api_key, get_model


def basic_chat_example():
    """Run a basic chat example."""
    print("💬 Basic Chat Example\n")

    # Load environment
    load_environment()

    try:
        # Initialize client
        client = ClaudeAPIClient(
            api_key=get_api_key(),
            model=get_model(),
        )

        # Simulate a chat conversation
        messages = [
            "Hello! How are you?",
            "What can you help me with?",
            "Tell me a joke",
        ]

        for msg in messages:
            print(f"User: {msg}")
            response = client.send_message(msg)
            print(f"Claude: {response}\n")

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    basic_chat_example()
