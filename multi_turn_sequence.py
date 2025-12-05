#!/usr/bin/env python3
"""
Multi-turn API sequence for Claude Sonnet 4
Makes 5 sequential requests with placeholders for prompts.
Handles long-running requests (1+ min).
"""

import os
from anthropic import Anthropic

# Initialize the Anthropic client
client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# Model configuration
MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
TIMEOUT = 300  # 5 minutes timeout for long-running requests

# Placeholder prompts and system prompts for each turn
# Each turn can have its own system prompt
TURNS = [
    {
        "system": "placeholder",
        "user": "placeholder"
    },
    {
        "system": "placeholder",
        "user": "placeholder"
    },
    {
        "system": "placeholder",
        "user": "placeholder"
    },
    {
        "system": "placeholder",
        "user": "placeholder"
    },
    {
        "system": "placeholder",
        "user": "placeholder"
    }
]

def make_api_request(turn_number, system_prompt, user_prompt, conversation_history):
    """
    Make a single API request to Claude.

    Args:
        turn_number: The current turn number (1-5)
        system_prompt: The system prompt for this turn
        user_prompt: The user prompt for this turn
        conversation_history: List of previous messages in the conversation

    Returns:
        The assistant's response text
    """
    print(f"\n{'='*60}")
    print(f"TURN {turn_number}/5")
    print(f"{'='*60}")
    print(f"System prompt: {system_prompt[:100]}{'...' if len(system_prompt) > 100 else ''}")
    print(f"User prompt: {user_prompt[:100]}{'...' if len(user_prompt) > 100 else ''}")

    # Add the new user message to the conversation
    conversation_history.append({
        "role": "user",
        "content": user_prompt
    })

    try:
        # Make the API request with extended timeout for long-running requests
        response = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=system_prompt,
            messages=conversation_history,
            timeout=TIMEOUT
        )

        # Extract the response text
        response_text = response.content[0].text

        # Add the assistant's response to the conversation history
        conversation_history.append({
            "role": "assistant",
            "content": response_text
        })

        print(f"\nResponse received (length: {len(response_text)} chars)")
        print(f"Preview: {response_text[:200]}{'...' if len(response_text) > 200 else ''}")

        return response_text

    except Exception as e:
        print(f"Error during API request: {e}")
        raise

def main():
    """Main function to execute the 5-turn sequence."""
    print("Starting Multi-Turn API Sequence")
    print(f"Model: {MODEL}")
    print(f"Number of turns: {len(TURNS)}")
    print(f"Timeout per request: {TIMEOUT}s")

    # Initialize conversation history
    conversation_history = []
    responses = []

    # Execute each turn sequentially
    for turn_number, turn in enumerate(TURNS, start=1):
        response = make_api_request(
            turn_number,
            turn["system"],
            turn["user"],
            conversation_history
        )
        responses.append(response)

    print(f"\n{'='*60}")
    print("SEQUENCE COMPLETE")
    print(f"{'='*60}")
    print(f"Total turns completed: {len(responses)}")
    print(f"Total messages in conversation: {len(conversation_history)}")

    return responses

if __name__ == "__main__":
    # Check for API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        print("Please set it with: export ANTHROPIC_API_KEY='your-api-key'")
        exit(1)

    main()
