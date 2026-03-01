# Ollama Chat Demo Files

Minimal examples to understand different ways to use local Ollama models.

## Files

### 1. `non_stream_chat.py`
**Non-streaming mode** - Get the complete reply at once.
```bash
python3 non_stream_chat.py
```
Use this when you need the full response before processing (e.g., parsing output, saving to file).

### 2. `stream_chat.py`
**Streaming mode** - Get reply token-by-token as it's generated.
```bash
python3 stream_chat.py
```
Use this for real-time user interaction (typing effect, progressive display).

### 3. `rag_demo.py`
**RAG (Retrieval Augmented Generation)** - Ask questions with document context.
```bash
python3 rag_demo.py
```
- Create a `docs/` folder in the same directory
- Add `.txt` files with knowledge (e.g., `docs/python.txt`)
- The script retrieves relevant docs and asks Ollama with context

Requires: `scikit-learn`

### 4. `rag_comparison.py` ⭐
**RAG Comparison** - Shows why RAG matters!
```bash
python3 rag_comparison.py
```
This is the **key demo for students**. It shows:
- ❌ **Without RAG**: Simple chat gives generic/vague answers (doesn't know about TechCorp)
- ✅ **With RAG**: Same question answered accurately using actual company documents

Perfect for explaining: "Why do we need RAG for custom data?"

Includes documents: company handbook, tech stack, hiring process (TechCorp example)

Requires: `scikit-learn`

### 5. `tools_agent_demo.py`
**Tools** - Use external data sources in responses.
```bash
python3 tools_agent_demo.py
```
Fetches real-time weather data and asks Ollama to give practical advice. Shows how to integrate external APIs and live data.

Requires: `requests`

## Setup

```bash
# Install dependencies
pip install ollama scikit-learn requests

# Ensure Ollama is running
ollama serve

# In another terminal, pull the model (optional - auto-downloads if missing)
ollama pull qwen3:0.6b
```

## Key Points for Students

1. **Simple is better** - Start with non-streaming, understand the basics
2. **Streaming = better UX** - Use streaming for interactive apps
3. **RAG = context matters** - Give the model documents to reference
4. **Tools = external knowledge** - Fetch real data from APIs/databases, don't rely on model knowledge

Each file is ~15-30 lines. Easy to understand and modify!
