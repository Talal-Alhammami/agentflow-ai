import os
from dotenv import load_dotenv

load_dotenv(override=True)

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

MODEL = os.getenv("MODEL", "qwen3:8b")

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

MAX_STEPS = 5