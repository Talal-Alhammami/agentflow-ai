from ollama import Client   
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

print("Testing connection to Ollama server...")
print(f"Ollama server URL: {OLLAMA_HOST}")

client = Client(host=OLLAMA_HOST)

response = client.chat(
    model="qwen3:8b",
    messages=[
        {"role": "user", "content": "What is the capital of Germany?"}
    ]
)   
print(response.message.content)
