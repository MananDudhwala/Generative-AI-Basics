# Generative AI Basics

A collection of hands-on Python examples covering foundational Generative AI and Agentic AI concepts—tokenization, prompt engineering, OpenAI & Hugging Face inference, local LLM serving with Ollama + FastAPI, a Chain-of-Thought tool-calling weather agent, and Retrieval-Augmented Generation (RAG) with Qdrant and Redis Queue (RQ).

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
├── rag/
│   ├── docker-compose.yml   # Local Qdrant vector DB service (port 6333)
│   ├── index.py             # PDF ingestion, chunking & embedding into Qdrant (rag-basics)
│   └── chat.py              # Interactive RAG Q&A over indexed PDF chunks
├── rag_queue/
│   ├── docker-compose.yml   # Local Redis service (port 6379)
│   ├── client/
│   │   └── rq_client.py     # Redis Queue (RQ) client setup
│   ├── queues/
│   │   └── worker.py        # Background RQ worker (process_query) querying Qdrant + OpenAI
│   ├── server.py            # FastAPI server exposing GET / and POST /chat (enqueues jobs)
│   └── main.py              # Uvicorn entrypoint running the server on port 8080
├── nodejs.pdf               # Sample PDF used for RAG indexing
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
- **RAG (`rag/`)**:
  - `index.py`: Loads `nodejs.pdf` with `PyPDFLoader`, splits it using `RecursiveCharacterTextSplitter`, generates embeddings with `OpenAIEmbeddings` (`text-embedding-3-large`), and stores them in Qdrant (`rag-basics` collection).
  - `chat.py`: Performs similarity search against Qdrant and answers user questions using `gpt-5` with page-number citations.
- **RAG Queue (`rag_queue/`)**: Asynchronous RAG API using FastAPI + Redis Queue (`rq`).
  - `server.py` / `main.py`: FastAPI server (`port 8080`) with `GET /` and `POST /chat` that enqueues queries via `rq_client.py` and returns a `job_id`.
  - `queues/worker.py`: Background worker function `process_query` that retrieves context from Qdrant (`rag-basics`) and generates responses via OpenAI (`gpt-5`).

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
   - `OPENAI_API_KEY` — required for `hello_world/`, `prompts/`, `weather_agent/`, `rag/`, and `rag_queue/`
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

- **RAG (`rag/`)**:
  ```zsh
  # Start Qdrant
  docker compose -f rag/docker-compose.yml up -d

  # Index the PDF, then chat
  python rag/index.py
  python rag/chat.py
  ```

- **RAG Queue (`rag_queue/`)**:
  ```zsh
  # Start Qdrant and Redis
  docker compose -f rag/docker-compose.yml up -d
  docker compose -f rag_queue/docker-compose.yml up -d

  # Start the RQ worker from the repo root (on macOS, disable fork safety or use SimpleWorker)
  OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES rq worker

  # Start the FastAPI server (port 8080)
  python -m rag_queue.main
  ```
