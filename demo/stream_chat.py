#!/usr/bin/env python3
"""Streaming demo: stream reply token-by-token from Ollama."""
from ollama import chat

response = chat(
    model="qwen3:0.6b",
    messages=[
        {
            "role": "user",
            "content": "Stream a short developer greeting and one tip."
        }
    ],
    stream=True
)

print("--- Streaming reply ---")
for chunk in response:
    print(chunk['message']['content'], end="", flush=True)
print()  # newline at end
