from __future__ import annotations
import math
import re
from collections import Counter
from typing import Any
REFUSAL_TEXT = "I don't have enough evidence in the retrieved chunks to answer that."
STOPWORDS = {"a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
             "has", "in", "is", "it", "of", "on", "or", "that", "the", "to",
             "we", "with", "you", "your"}
def chunk_documents(documents: list[dict[str, str]], chunk_size: int = 60, overlap: int = 15) -> list[dict[str, Any]]:
    cosine similarity between real embeddings)."""
    if not query_tokens or not chunk_tokens:
        return 0.0
    query_counts = Counter(query_tokens)
    chunk_counts = Counter(chunk_tokens)
    overlap = sum(min(query_counts[t], chunk_counts[t]) for t in query_counts)
    return overlap / math.sqrt(len(query_tokens) * len(chunk_tokens))
def retrieve(question: str, chunks: list[dict[str, Any]], top_k: int = 3) -> list[dict[str, Any]]:
    query_tokens = tokenize(question)
    scored = []
    for chunk in chunks:
        chunk_tokens = tokenize(chunk["text"])
        score = score_chunk(query_tokens, chunk_tokens)
        scored.append({**chunk, "score": round(score, 3)})
    return sorted(scored, key=lambda c: c["score"], reverse=True)[:top_k]
def split_sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
def generate_answer(question: str, retrieved: list[dict[str, Any]], min_score: float = 0.05) -> str:
