```
docs/iteration_01_full_story_baseline.md
```

---

# Iteration 01 — Full Story Embedding Baseline

## 1. Objective

Establish a minimal working Retrieval-Augmented Generation (RAG) baseline using:

* Full-story embeddings
* Single-vector per story
* Cosine similarity search
* pgvector (HNSW index)
* `all-MiniLM-L6-v2` embedding model

Goal:
Validate end-to-end semantic retrieval behavior before introducing chunking or enrichment.

---

## 2. System Configuration

### Language

Python 3.10.11 (venv isolated environment)

### Embedding Model

`sentence-transformers/all-MiniLM-L6-v2`

* 384 dimensions
* Float32 vectors
* Local inference
* No API dependency

### Vector Database

PostgreSQL (Docker container)
pgvector extension enabled

### Index Type

HNSW

```sql
CREATE INDEX stories_embedding_idx
ON stories
USING hnsw (embedding vector_cosine_ops);
```

### Chunking Strategy

None.

Each story stored as a single embedding vector.

### Retrieval Method

Cosine distance:

```sql
embedding <=> %s::vector
```

Similarity calculated as:

```
similarity = 1 - distance
```

Top-K = 5

---

## 3. Test Corpus

Corpus Size: 1 story
Story Length: ~800–900 words
Theme: Secret dog school / responsibility / friendship

Used as initial semantic sanity check.

---

## 4. Query Tests and Observed Results

| Query                            | Similarity | Observations                                      |
| -------------------------------- | ---------- | ------------------------------------------------- |
| "Story about secret dog schools" | 0.5258     | Thematically aligned                              |
| "Tipsy my lovely pet"            | 0.4860     | Character-based semantic match                    |
| "Secret school for dragons"      | 0.2794     | Partial concept match, subject mismatch penalized |
| "Song of fire and ice"           | 0.0690     | Semantically unrelated                            |
-----------------------------------------------------------------------------------------------------

---

## 5. Observations

### 5.1 Full-Story Embedding Behavior

* Works correctly for broad semantic matching.
* Related queries cluster in 0.4–0.5 range.
* Exact thematic alignment does not exceed ~0.6.
* Long story length dilutes theme concentration.
* Multiple sub-themes reduce embedding sharpness.

Implication:
Full-story embeddings produce broad but shallow semantic representation.

---

### 5.2 Semantic Gradient Quality

Model distinguishes:

* Related concept with subject mismatch (dragons vs dogs)
* Completely unrelated content

Embedding space behaves as expected.

---

### 5.3 Similarity Range Insight

Observed:

* Strong thematic match ≈ 0.52
* Character-based match ≈ 0.48
* Partial thematic overlap ≈ 0.28
* Unrelated ≈ 0.07

This provides baseline threshold intuition:

Possible preliminary bands:

* > 0.5 → strong alignment
* 0.3–0.5 → moderate alignment
* <0.2 → weak alignment

(Not final thresholds — observational only.)

---

## 6. Identified Limitations

1. Theme dilution due to full-story averaging.
2. Character references nearly as strong as core thematic query.
3. No metadata filtering.
4. No diversity logic.
5. No multi-vector indexing.
6. Corpus too small to evaluate ranking robustness.

---

## 7. Architectural Implications

This baseline confirms:

* End-to-end embedding + storage + retrieval pipeline works.
* pgvector + HNSW operates correctly.
* Cosine similarity behaves predictably.
* Local embedding model is sufficient for experimentation.

However:

* Full-story embedding likely insufficient at larger corpus scale.
* Precision improvements may require:

  * Chunking
  * Summary embedding
  * Scene segmentation
  * Hybrid scoring

These will be evaluated in future iterations.

---

## 8. Next Iteration Candidate Directions

Possible next experiments:

1. Multiple stories, same baseline.
2. Paragraph-level chunking.
3. Summary-only embedding.
4. Compare HNSW vs IVFFlat.
5. Add metadata filtering.
6. Add Top-K diversity logic.

Iteration 02 decision pending.

---

## 9. Meta-Reflection (Process)

This iteration intentionally used a naive baseline:

* No enrichment
* No chunking
* No advanced retrieval logic

Purpose:
Create a control configuration for future comparative analysis.

---

End of Iteration 01.
