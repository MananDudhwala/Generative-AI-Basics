# Generative AI Basics

A collection of hands-on Python examples covering foundational Generative AI and Agentic AI concepts—tokenization, prompt engineering, OpenAI & Hugging Face inference, local LLM serving with Ollama + FastAPI, and a Chain-of-Thought tool-calling weather agent.

## Project Structure

```text
.
├── Tokenization/
│   └── main.py              # Token encoding & decoding using tiktoken (gpt-4o)
├── hello_world/
│   └── main.py              # Basic OpenAI Chat Completions example (gpt-4o-mini)
├── prompts/
│   ├── zeroshot.py          # Zero-shot prompting with role constraints
│   ├── few.py               # Few-shot prompting with structured JSON output
│   ├── persona.py           # Persona-based system prompting
│   ├── cot.py               # Interactive Chain-of-Thought (START -> PLAN -> OUTPUT)
│   └── prompt_style.md      # Notes on prompt styles (e.g., Alpaca)
├── Hugging face basic/
│   └── main.py              # Text generation via transformers pipeline (google/gemma-3-1b-it)
├── ollama_fastapi/
│   └── server.py            # FastAPI server wrapping a local Ollama client (qwen3:0.6b)
├── weather_agent/
│   ├── agent.py             # Interactive CoT weather agent with OpenWeatherMap tool calling
│   └── main.py              # Weather API helper & basic OpenAI query script
├── requirements.txt         # Python dependencies
└── .gitignore
```

## Modules Overview

- **Tokenization (`Tokenization/main.py`)**: Demonstrates encoding text into token IDs and decoding token IDs back to text using `tiktoken` for `gpt-4o`.
- **Hello World (`hello_world/main.py`)**: Minimal OpenAI `chat.completions.create` call using `gpt-4o-mini` with a math-only system prompt.
- **Prompt Engineering (`prompts/`)**:
  - `zeroshot.py`: Direct instruction prompting without examples.
  - `few.py`: Provides input/output examples and requests JSON-formatted responses.
  - `persona.py`: Configures the model to respond in character.
  - `cot.py`: Runs a multi-step JSON Chain-of-Thought loop (`START`, `PLAN`, `OUTPUT`) in the terminal.
- **Hugging Face (`Hugging face basic/main.py`)**: Uses `transformers.pipeline("text-generation", model="google/gemma-3-1b-it")` for local inference.
- **Ollama + FastAPI (`ollama_fastapi/server.py`)**: Exposes `GET /` and `POST /chat` endpoints that forward user messages to a local Ollama instance (`http://localhost:11434`) using `qwen3:0.6b`.
- **Weather Agent (`weather_agent/agent.py`)**: An interactive terminal agent using `gpt-4o-mini` in JSON mode that plans steps (`START`, `PLAN`), invokes `get_weather(city)` via OpenWeatherMap (`TOOL` / `OBSERVE`), and returns a final answer (`OUTPUT`).

## Setup

1. **Create and activate a virtual environment** (from the repo root):
   ```zsh
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies**:
   ```zsh
   pip install -r requirements.txt
   ```

3. **Configure environment variables**:
   Create `.env` files (ignored by Git) in the folders that use APIs:
   - `OPENAI_API_KEY` — required for `hello_world/`, `prompts/`, and `weather_agent/`
   - `OPENWEATHER_API_KEY` — required for `weather_agent/`

## Running Examples

- **Standalone scripts**:
  ```zsh
  python Tokenization/main.py
  python hello_world/main.py
  python prompts/cot.py
  python weather_agent/agent.py
  ```

- **Ollama FastAPI server** (requires [Ollama](https://ollama.com/) running locally with `qwen3:0.6b` pulled via `ollama pull qwen3:0.6b`):
  ```zsh
  uvicorn ollama_fastapi.server:app --reload
  ```
