"""
Example: Function Calling / Tool Use
Demonstrates how to use Claude's function calling capabilities
"""

from anthropic import Anthropic
from src.utils import load_environment, get_api_key, get_model
import json


def function_calling_example():
    """Demonstrate function calling with Claude."""
    print("🔧 Function Calling Example\n")

    # Load environment
    load_environment()

    try:
        # Initialize Anthropic client
        client = Anthropic(api_key=get_api_key())
        model = get_model()

        # Define tools that Claude can use
        tools = [
            {
                "name": "get_weather",
                "description": "Get the weather for a location",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "location": {
                            "type": "string",
                            "description": "The city and state, e.g. San Francisco, CA",
                        },
                    },
                    "required": ["location"],
                },
            },
            {
                "name": "calculate",
                "description": "Perform mathematical calculations",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "operation": {
                            "type": "string",
                            "enum": ["add", "subtract", "multiply", "divide"],
                            "description": "The operation to perform",
                        },
                        "a": {"type": "number", "description": "First number"},
                        "b": {"type": "number", "description": "Second number"},
                    },
                    "required": ["operation", "a", "b"],
                },
            },
        ]

        # Function implementations
        def get_weather(location):
            """Mock weather function"""
            return f"Weather in {location}: Sunny, 72°F"

        def calculate(operation, a, b):
            """Mock calculator function"""
            if operation == "add":
                return a + b
            elif operation == "subtract":
                return a - b
            elif operation == "multiply":
                return a * b
            elif operation == "divide":
                return a / b if b != 0 else "Error: Division by zero"

        # Make API call
        messages = [
            {
                "role": "user",
                "content": "What's the weather in San Francisco and what's 15 * 3?",
            }
        ]

        print("User: What's the weather in San Francisco and what's 15 * 3?\n")

        response = client.messages.create(
            model=model,
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )

        # Process response
        print(f"Claude Response (stop_reason: {response.stop_reason}):\n")

        # Handle tool use
        if response.stop_reason == "tool_use":
            for content_block in response.content:
                if content_block.type == "tool_use":
                    tool_name = content_block.name
                    tool_input = content_block.input

                    print(f"🔨 Using tool: {tool_name}")
                    print(f"   Input: {json.dumps(tool_input, indent=2)}")

                    # Execute the tool
                    if tool_name == "get_weather":
                        result = get_weather(**tool_input)
                    elif tool_name == "calculate":
                        result = calculate(**tool_input)
                    else:
                        result = "Unknown tool"

                    print(f"   Result: {result}\n")
        else:
            # Print text response
            for content_block in response.content:
                if hasattr(content_block, "text"):
                    print(content_block.text)

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    function_calling_example()
