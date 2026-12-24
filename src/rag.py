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
for file in Path("docs").glob("*.md"):
    chunks += [p.strip() for p in file.read_text(encoding="utf-8").split("\n\n") if p.strip()]

#Embedding the chunk vectors
chunk_vectors = embedding(chunks)
print(f"Embedded {len(chunks)} chunks into {len(chunk_vectors)} vectors")

#Retrieval
def retrieve(question, top_k=3):
    question_vector = embedding([question])[0]
    scores = chunk_vectors @ question_vector / (np.linalg.norm(chunk_vectors,axis=1) * np.linalg.norm(question_vector))
    return [chunks[i] for i in np.argsort(scores)[::-1][:top_k]]

while True:
    question = input("Ask: ")
    context = "\n\n".join(retrieve(question))
    print(context)
    prompt = f"""Answer the question using ONLY the context below.
If the answer isn't in the context, say "I don't know".

Context:
{context}

Question: {question}"""
    print("\n" + chat(prompt) + "\n")
