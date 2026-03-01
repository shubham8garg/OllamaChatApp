#!/usr/bin/env python3
"""Non-streaming demo: get full reply at once from Ollama."""
from ollama import chat

response = chat(
    model="qwen3:0.6b",
    messages=[
        {
            "role": "user",
            "content": "Write a short greeting and one tip for developers."
        }
    ]
)

print("--- Reply (non-stream) ---")
print(response['message']['content'])
