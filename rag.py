import os
import requests
import numpy as np
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
OLLAMA = os.getenv("OLLAMA")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
CHAT_MODEL = os.getenv("CHAT_MODEL")

#Embedding the text using the ollama embedding models
def embedding(message):
    r = requests.post(f"{OLLAMA}/api/embed", json={"model": EMBEDDING_MODEL, "input":message})
    return np.array(r.json()["embedding"])

#Send chunks plus prompt to LLM for completion
def chat(prompt):
    r = requests.post(f"{OLLAMA}/api/chat", json = {
        "model": CHAT_MODEL, "stream": False,
        "messages": [
            {"role": "user", "content": prompt}]
    })
    return r.json()["message"]["content"]