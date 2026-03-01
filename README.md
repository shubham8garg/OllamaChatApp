# Ollama demo scripts

This folder contains small demo scripts showing different ways to call your local Ollama model `qwe3:0.6b` via the CLI.

Files
- `demo/non_stream_chat.py` — single-request, non-streaming call to Ollama.
- `demo/stream_chat.py` — attempts to call Ollama with `--stream` and prints output as it arrives.
- `demo/rag_demo.py` — simple RAG demo: retrieves top files from `./docs` using TF-IDF, then calls Ollama with the retrieved context.
- `demo/tools_agent_demo.py` — simple agent demo that fetches a Wikipedia summary (tool) and asks Ollama to synthesize an answer.
- `requirements.txt` — Python packages used by the demos (`requests`, `scikit-learn`).

Usage

1. (Optional) Create a virtualenv and install requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Non-streaming chat:

```bash
python demo/non_stream_chat.py -p "Say hello and give one coding tip."
```

3. Streaming chat (if your `ollama` CLI supports `--stream`):

```bash
python demo/stream_chat.py -p "Stream a short greeting and tip."
```

4. RAG demo:

- Put plain text files under `docs/` (one file per document). Then run:

```bash
python demo/rag_demo.py -q "What is important about the Python programming language?"
```

5. Tools / Agent demo (Wikipedia tool example):

```bash
python demo/tools_agent_demo.py -t "Python_(programming_language)"
```

Notes
- These scripts call the `ollama` CLI; ensure `ollama` is installed, on your PATH, and the model `qwe3:0.6b` is downloaded.
- CLI flags for streaming (`--stream`) may vary depending on your Ollama version — adjust `demo/stream_chat.py` if needed.
- The RAG demo uses `scikit-learn` TF-IDF; for production demos consider a vector DB like FAISS or Milvus.

If you want, I can:
- Add a single launcher script that runs all demos in sequence.
- Convert these to Node.js or shell scripts.
- Add more robust agent tooling (LangChain-style orchestration).
