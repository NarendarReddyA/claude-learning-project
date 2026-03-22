"""
Main entry point for the Claude Learning Project
"""

from src.utils import load_environment, get_api_key, get_model, format_conversation
from src.api_client import ClaudeAPIClient


def main():
    """Main function to demonstrate basic Claude API usage."""
    print("🚀 Claude Learning Project - Main Script\n")

    # Load environment variables
    if load_environment():
        print("✓ Environment variables loaded from .env\n")
    else:
        print("⚠ .env file not found, using system environment variables\n")

    try:
        # Initialize the API client
        api_key = get_api_key()
        model = get_model()
        print(f"📦 Initializing Claude API client...")
        print(f"   Model: {model}\n")

        client = ClaudeAPIClient(api_key=api_key, model=model)

        # Example 1: Simple question
        print("=" * 50)
        print("Example 1: Simple Question")
        print("=" * 50)
        response = client.send_message("What is Python?")
        print(f"\nAssistant: {response}\n")

        # Example 2: Follow-up question (demonstrating context)
        print("=" * 50)
        print("Example 2: Follow-up Question")
        print("=" * 50)
        response = client.send_message("What are its main uses?")
        print(f"\nAssistant: {response}\n")

        # Example 3: Using a system prompt
        print("=" * 50)
        print("Example 3: With System Prompt")
        print("=" * 50)
        client.clear_history()
        system_prompt = "You are a helpful Python programming tutor. Explain concepts clearly and provide examples."
        response = client.send_message(
            "Explain list comprehension in Python",
            system_prompt=system_prompt,
        )
        print(f"\nAssistant: {response}\n")

        # Display conversation history
        print("=" * 50)
        print("Conversation History")
        print("=" * 50)
        history = client.get_history()
        print(format_conversation(history))

    except ValueError as e:
        print(f"❌ Error: {e}")
        print(
            "Please make sure to set up your .env file with your ANTHROPIC_API_KEY"
        )


if __name__ == "__main__":
    main()
