import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv(override=True)

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

MODEL = os.getenv("MODEL", "qwen3:8b")

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

MAX_STEPS = 5

# connect python to the OpenAI client using the OLLAMA_HOST and API key 
CLIENT = OpenAI(
    base_url = f"{OLLAMA_HOST.strip('/')}/v1",
    api_key="ollama"
)