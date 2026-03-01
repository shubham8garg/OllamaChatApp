from ollama import chat
from ollama import ChatResponse

response: ChatResponse = chat(model ="qwen3:0.6b", messages=[
  {
    "role": "user",
    "content": "How many hours are there in a day?"
  }
], stream=True)

for chunk in response:
    print(chunk['message']['content'], end="", flush=True)