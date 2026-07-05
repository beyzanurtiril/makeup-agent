# Cool-Toned Makeup Recommender Agent

A simple AI agent that recommends cool-toned makeup products (lipstick, eyeshadow,
concealer, etc.) by category, using real-time web search.

## How it works

This is a tool-calling LLM agent built with:
- **Gemini API** (`gemini-2.5-flash`) as the reasoning engine
- **Tavily API** for real-time web search
- A custom `save_favorite` tool to bookmark products during the session

The agent is instructed to always search the web before answering, rather than
relying only on the model's training data, so recommendations reflect current
products and shades.

## Setup

```bash
pip install google-genai tavily-python
```

Get free API keys (no credit card required):
- Gemini: https://aistudio.google.com/apikey
- Tavily: https://tavily.com (1,000 free searches/month)

Set them as environment variables:

```bash
# macOS / Linux
export GEMINI_API_KEY="your-key-here"
export TAVILY_API_KEY="your-key-here"

# Windows PowerShell
$env:GEMINI_API_KEY="your-key-here"
$env:TAVILY_API_KEY="your-key-here"
```

## Run

```bash
python makeup_agent.py
```

You'll be prompted to type a category (e.g. "lipstick", "eyeshadow"). Type `q` to quit.

## Example

```
You: lipstick

MAC
- Ruby Woo: A classic blue-based red, iconic for cool undertones.
- Snob: A blue-toned lilac pink, elegant on fair, cool-toned skin.
...
```