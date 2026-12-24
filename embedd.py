from pathlib import Path
from qdrant_client import models
import ollama
from db import client

COLLECTION = "Sl_laws"
VECTOR_SIZE = 768  # nomic-embed-text output dimension

# 2. Create collection if it doesn't exist
if not client.collection_exists(COLLECTION):
    client.create_collection(
        collection_name= COLLECTION,
        vectors_config=models.VectorParams(
            size=VECTOR_SIZE,
            distance=models.Distance.COSINE,
        ),
    )

# 3. Read, chunk by "## ", embed, and build PointStructs
points = []
point_id = 1

for md_file in sorted(Path("docs").glob("*.md")):
    raw = md_file.read_text(encoding="utf-8")
    _, frontmatter, body = raw.split("---", 2)

    meta = {}
    for line in frontmatter.strip().splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"')

    for section in body.split("\n## "):
        section = section.strip()
        if not section:
            continue

        lines = section.splitlines()
        title = lines[0].lstrip("# ").strip()
        text = "\n".join(lines[1:]).strip()

        embed_input = f"{title}\n{text}"
        vector = ollama.embeddings(
            model="nomic-embed-text",
            prompt=embed_input,
        )["embedding"]

        points.append(
            models.PointStruct(
                id=point_id,
                vector=vector,
                payload={
                    "doc_id": meta.get("doc_id"),
                    "source_type": meta.get("source_type"),
                    "section_title": title,
                    "text": text,
                },
            )
        )
        point_id += 1

# 4. Upload to Qdrant Cloud
client.upsert(collection_name=COLLECTION, points=points, wait=True)

info = client.get_collection(COLLECTION)
print(f"Done! Collection '{COLLECTION}' now has {info.points_count} points.")
