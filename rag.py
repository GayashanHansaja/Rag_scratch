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
    r = requests.post(f"{OLLAMA}/api/embed", json={
        "model": EMBEDDING_MODEL, "input":message
    })
    return np.array(r.json()["embeddings"])

#Send chunks plus prompt to LLM for completion
def chat(prompt):
    r = requests.post(f"{OLLAMA}/api/chat", json = {
        "model": CHAT_MODEL, "stream": False,
        "messages": [
            {"role": "user", "content": prompt}]
    })
    return r.json()["message"]["content"]

#chunking the documentation into smaller pieces for embedding
chunks = []
for file in Path("doc").glob("*.md"):
    chunks += [p.strip() for p in file.read_text(encoding="utf-8").split("\n\n") if p.strip()]

#Embedding the chunk vectors
chunk_vectors = embedding(chunks)
print(f"Embedded {len(chunks)} chunks into {len(chunk_vectors)} vectors")