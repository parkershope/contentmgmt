# Multi-Turn API Sequence for Claude Sonnet 4

A simple Python script that makes 5 sequential API requests to Claude Sonnet 4 with support for long-running requests (1+ minutes).

## Features

- 5 sequential turns with the Claude API
- **Different system prompt for each turn**
- Maintains conversation history across turns
- Extended timeout support (5 minutes per request)
- Placeholder prompts ready to be customized
- Clear progress logging for each turn

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set your Anthropic API key:
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

## Usage

Run the script:
```bash
python multi_turn_sequence.py
```

## Customizing Prompts

Edit the `TURNS` list in `multi_turn_sequence.py` to replace the placeholders with your actual prompts. Each turn has its own system prompt and user prompt:

```python
TURNS = [
    {
        "system": "Your first system prompt here",
        "user": "Your first user prompt here"
    },
    {
        "system": "Your second system prompt here",
        "user": "Your second user prompt here"
    },
    {
        "system": "Your third system prompt here",
        "user": "Your third user prompt here"
    },
    {
        "system": "Your fourth system prompt here",
        "user": "Your fourth user prompt here"
    },
    {
        "system": "Your fifth system prompt here",
        "user": "Your fifth user prompt here"
    }
]
```

This allows you to customize both the system behavior and user input for each turn independently.

## Configuration

You can adjust these settings in the script:

- `MODEL`: The Claude model to use (default: "claude-sonnet-4-20250514")
- `MAX_TOKENS`: Maximum tokens in the response (default: 4096)
- `TIMEOUT`: Request timeout in seconds (default: 300)

## Output

The script will display:
- Progress for each turn (turn number, system prompt, user prompt)
- Preview of each request and response
- Total conversation statistics at the end
