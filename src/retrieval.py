import os
from pathlib import Path
from qdrant_client import models
from dotenv import load_dotenv
import ollama
from db import client

load_dotenv()
OLLAMA = os.getenv("OLLAMA")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
CHAT_MODEL = os.getenv("CHAT_MODEL")

# 2. Retrieve from Qdrant Cloud (optional source_type filter)
def retrieve_chunks(query: str, top_k: int = 4, source_type: str | None = None):
    query_vec = ollama.embeddings(model=EMBEDDING_MODEL, prompt=query)["embedding"]

    query_filter = None
    if source_type:
        query_filter = models.Filter(
            must=[
                models.FieldCondition(
                    key="source_type",
                    match=models.MatchValue(value=source_type),
                )
            ]
        )

    response = client.query_points(
        collection_name="Sl_laws",
        query=query_vec,
        query_filter=query_filter,
        limit=top_k,
    )
    return response.points

# 3. Build structured context block for the LLM
def format_context(points) -> str:
    blocks = []
    for i, hit in enumerate(points, start=1):
        p = hit.payload
        blocks.append(
            f"[Source {i}] "
            f"Doc ID: {p.get('doc_id')} | "
            f"Type: {p.get('source_type')} | "
            f"Section: {p.get('section_title')}\n"
            f"{p.get('text')}"
        )
    return "\n\n---\n\n".join(blocks)

# 4. Generate strictly grounded, cited answer
SYSTEM_PROMPT = """You are a precise Sri Lankan immigration law retrieval assistant.
Follow these rules strictly:
1. Answer ONLY using the provided Sources below. Do NOT use outside knowledge or assume facts not stated in the text.
2. Cite the exact Doc ID and Section title inline for every factual claim, e.g., [LK-IE-ACT-CH351, Section 14].
3. If the provided Sources do not contain enough information to answer the question, respond strictly with:
   "The provided statutory provisions do not contain enough information to answer this."
4. Keep the answer clear, concise, and factual.
5. Note at the end: "Note: This is an informational summary of retrieved statutory text, not formal legal advice."
"""

def answer_question(query: str, top_k: int = 4, source_type: str | None = None, debug: bool = True):
    hits = retrieve_chunks(query, top_k=top_k, source_type=source_type)

    if debug:
        print("\n=== RETRIEVED CHUNKS ===")
        for i, h in enumerate(hits, start=1):
            print(f"  {i}. [{h.score:.3f}] {h.payload['doc_id']} | {h.payload['section_title']}")

    if not hits:
        return "No relevant statutory provisions were found."

    context = format_context(hits)
    user_prompt = f"SOURCES:\n{context}\n\nQUESTION:\n{query}\n\nANSWER:"

    response = ollama.chat(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        options={
            "temperature": 0.1,  # low temperature keeps legal answers deterministic
        },
    )
    return response["message"]["content"]

# 5. Quick Test Suite
if __name__ == "__main__":
    test_questions = [
        ("Direct Lookup", "Can I work remotely or unpaid on a tourist ETA in Sri Lanka?"),
        ("Exact Section", "What changed under Section 14 in the 2021 amendment?"),
        ("Multi-Factor", "What happens if a tourist overstays or breaches their visa conditions?"),
        ("Unanswerable", "What is the penalty for driving without a license in Sri Lanka?"),
    ]

    for label, q in test_questions:
        print(f"\n{'='*60}")
        print(f"[{label}] Q: {q}")
        ans = answer_question(q, top_k=3, debug=True)
        print("\n=== LLM ANSWER ===")
        print(ans)