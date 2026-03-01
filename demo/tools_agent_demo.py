#!/usr/bin/env python3
"""Tools demo: fetch real weather data via API, then ask Ollama based on the data."""
try:
    import requests
except ImportError:
    print("Error: requests library not found. Install with: pip install requests")
    exit(1)

from ollama import chat

# Tool: Fetch real weather data (free public API, no authentication)
def get_weather(city: str) -> str:
    try:
        url = f"https://wttr.in/{city}?format=j1"
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            data = r.json()
            current = data["current_condition"][0]
            temp = current["temp_C"]
            desc = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]
            wind = current["windspeedKmph"]
            return f"{city}: {temp}°C, {desc}, Humidity: {humidity}%, Wind: {wind} km/h"
    except Exception as e:
        print(f"Error fetching weather: {e}")
    return ""

# Call the tool
print("[tool] Fetching live weather data...")
weather = get_weather("San Francisco")

if not weather:
    print("Tool failed to fetch weather data.")
    exit(1)

print(f"[tool] Got: {weather}\n")

# Ask Ollama with the real weather data
print("[llm] Asking Ollama...")
response = chat(
    model="qwen3:0.6b",
    messages=[
        {
            "role": "user",
            "content": f"Current weather: {weather}\n\nGive packing advice and one activity suggestion."
        }
    ]
)

print("\n--- Travel Advice (based on real weather tool) ---")
print(response['message']['content'])
