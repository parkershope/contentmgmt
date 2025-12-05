# Multi-Turn API Sequence for Claude Sonnet 4

A simple Python script that makes 5 sequential API requests to Claude Sonnet 4 with support for long-running requests (1+ minutes).

## Features

- 5 sequential turns with the Claude API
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

Edit the `PROMPTS` list in `multi_turn_sequence.py` to replace the placeholders with your actual prompts:

```python
PROMPTS = [
    "Your first prompt here",
    "Your second prompt here",
    "Your third prompt here",
    "Your fourth prompt here",
    "Your fifth prompt here"
]
```

## Configuration

You can adjust these settings in the script:

- `MODEL`: The Claude model to use (default: "claude-sonnet-4-20250514")
- `MAX_TOKENS`: Maximum tokens in the response (default: 4096)
- `TIMEOUT`: Request timeout in seconds (default: 300)

## Output

The script will display:
- Progress for each turn
- Preview of each request and response
- Total conversation statistics at the end
