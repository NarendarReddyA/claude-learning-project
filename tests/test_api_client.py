"""
Unit tests for the API client module
"""

import os
import pytest
from src.api_client import ClaudeAPIClient


class TestClaudeAPIClient:
    """Test cases for ClaudeAPIClient class"""

    def test_client_initialization_with_api_key(self):
        """Test that client initializes with provided API key"""
        api_key = "test_key_12345"
        client = ClaudeAPIClient(api_key=api_key)
        assert client.api_key == api_key

    def test_client_initialization_from_env(self):
        """Test that client initializes from environment variable"""
        test_key = "env_test_key"
        os.environ["ANTHROPIC_API_KEY"] = test_key
        try:
            client = ClaudeAPIClient()
            assert client.api_key == test_key
        finally:
            del os.environ["ANTHROPIC_API_KEY"]

    def test_client_raises_error_without_api_key(self):
        """Test that client raises error when API key is not provided"""
        # Remove API key from environment if it exists
        api_key_backup = os.environ.pop("ANTHROPIC_API_KEY", None)
        try:
            with pytest.raises(ValueError):
                ClaudeAPIClient()
        finally:
            if api_key_backup:
                os.environ["ANTHROPIC_API_KEY"] = api_key_backup

    def test_client_sets_model(self):
        """Test that client sets the correct model"""
        api_key = "test_key"
        model = "claude-3-5-sonnet-20241022"
        client = ClaudeAPIClient(api_key=api_key, model=model)
        assert client.model == model

    def test_conversation_history_initialization(self):
        """Test that conversation history is initialized as empty"""
        api_key = "test_key"
        client = ClaudeAPIClient(api_key=api_key)
        assert client.conversation_history == []

    def test_clear_history(self):
        """Test that conversation history can be cleared"""
        api_key = "test_key"
        client = ClaudeAPIClient(api_key=api_key)
        # Manually add a message to history
        client.conversation_history.append({"role": "user", "content": "Test"})
        assert len(client.conversation_history) == 1
        # Clear history
        client.clear_history()
        assert client.conversation_history == []

    def test_get_history(self):
        """Test that conversation history can be retrieved"""
        api_key = "test_key"
        client = ClaudeAPIClient(api_key=api_key)
        client.conversation_history = [
            {"role": "user", "content": "Hello"},
            {"role": "assistant", "content": "Hi there!"},
        ]
        history = client.get_history()
        assert len(history) == 2
        assert history[0]["role"] == "user"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
