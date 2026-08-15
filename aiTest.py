import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "qwen2.5:3b",
    "prompt": "Explain artificial intelligence in three simple sentences.",
    "stream": False
}

response = requests.post(url, json=data)

print(response.json()["response"])