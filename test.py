import requests

prompt = "Hello, say something like a friend would."
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "mistral", "prompt": prompt, "stream": False},
)
print(response.json())
