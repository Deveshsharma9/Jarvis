import os
import requests

API_KEY = os.getenv("GEMINI_API_KEY")

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

question = input("You: ")

response = requests.post(
    url,
    headers={
        "Content-Type": "application/json",
        "X-goog-api-key": API_KEY
    },
    json={
        "contents": [
            {
                "parts": [
                    {"text": question}
                ]
            }
        ]
    }
)

data = response.json()

try:
    answer = data["candidates"][0]["content"]["parts"][0]["text"]
    print("Jarvis:", answer)
except:
    print("Error:", data)
