from sentence_transformers import SentenceTransformer
import numpy as np
from db import get_connection

model = SentenceTransformer("all-MiniLM-L6-v2")

query_text = "Song of fire and ice"

query_embedding = model.encode(query_text)
query_embedding = query_embedding.astype(np.float32).tolist()

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT id, title,
                   embedding <=> %s::vector AS distance
            FROM stories
            ORDER BY embedding <=> %s::vector
            LIMIT 5;
            """,
            (query_embedding, query_embedding),
        )

        results = cur.fetchall()

print("\nTop Results:\n")

for row in results:
    story_id, title, distance = row
    similarity = 1 - distance
    print(f"ID: {story_id}")
    print(f"Title: {title}")
    print(f"Similarity: {similarity:.4f}")
    print("-" * 40)
