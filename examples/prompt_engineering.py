"""
Example: Prompt Engineering
Demonstrates different prompting techniques and their effects
"""

from src.api_client import ClaudeAPIClient
from src.utils import load_environment, get_api_key, get_model


def prompt_engineering_example():
    """Demonstrate various prompt engineering techniques."""
    print("📝 Prompt Engineering Examples\n")

    # Load environment
    load_environment()

    try:
        client = ClaudeAPIClient(
            api_key=get_api_key(),
            model=get_model(),
        )

        # Example 1: Basic prompt
        print("=" * 60)
        print("Example 1: Basic Prompt")
        print("=" * 60)
        client.clear_history()
        response = client.send_message("What is machine learning?")
        print(f"Response: {response}\n")

        # Example 2: Detailed system prompt with role
        print("=" * 60)
        print("Example 2: Role-Based System Prompt")
        print("=" * 60)
        client.clear_history()
        system_prompt = """You are an expert machine learning engineer with 10 years of experience. 
Explain concepts clearly, provide practical examples, and mention relevant tools and frameworks."""

        response = client.send_message(
            "What is machine learning?",
            system_prompt=system_prompt,
        )
        print(f"Response: {response}\n")

        # Example 3: Few-shot prompting
        print("=" * 60)
        print("Example 3: Few-Shot Prompting")
        print("=" * 60)
        client.clear_history()
        response = client.send_message(
            """Classify the sentiment of these reviews:

Review 1: "This product is amazing! I love it." → Sentiment: Positive
Review 2: "Terrible quality, very disappointed." → Sentiment: Negative
Review 3: "It's okay, nothing special." → Sentiment:""",
            system_prompt="You are a sentiment analysis expert. Classify sentiment as Positive, Negative, or Neutral.",
        )
        print(f"Response: {response}\n")

        # Example 4: Structured output
        print("=" * 60)
        print("Example 4: Structured Output")
        print("=" * 60)
        client.clear_history()
        response = client.send_message(
            """Extract the following information from this text and return as JSON:
Text: "John Smith works as a software engineer at Google. He has 5 years of experience."

Return format: {"name": "...", "position": "...", "company": "...", "experience": "..."}""",
            system_prompt="You are a data extraction expert. Always return valid JSON.",
        )
        print(f"Response: {response}\n")

        # Example 5: Step-by-step reasoning (Chain of Thought)
        print("=" * 60)
        print("Example 5: Chain of Thought Reasoning")
        print("=" * 60)
        client.clear_history()
        response = client.send_message(
            """Solve this problem step by step:
If a train travels 60 mph for 2 hours, then 80 mph for 3 hours, what's the average speed?""",
            system_prompt="""You are a math tutor. For any problem:
1. Break it down into steps
2. Show your work clearly
3. Explain your reasoning
4. Give the final answer""",
        )
        print(f"Response: {response}\n")

        # Example 6: Constraints and guidelines
        print("=" * 60)
        print("Example 6: Constraints and Guidelines")
        print("=" * 60)
        client.clear_history()
        response = client.send_message(
            "Explain quantum computing",
            system_prompt="""You are an AI assistant with these constraints:
- Keep explanations brief (max 3 sentences)
- Use simple language (avoid jargon)
- Include one practical application example""",
        )
        print(f"Response: {response}\n")

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    prompt_engineering_example()
