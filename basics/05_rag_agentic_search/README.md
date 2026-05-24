# 05 — RAG & Agentic Search

Build a small retrieval stack from scratch. Each notebook layers on top of the previous one to end up with a hybrid (lexical + semantic) retriever over a single markdown report.

| Notebook | What it covers |
| --- | --- |
| `001_chunking.ipynb` | Three chunking strategies: fixed-character window with overlap, sentence-based, and markdown-section-based |
| `002_embeddings.ipynb` | Generating embeddings with VoyageAI (`voyage-3-large`) and using cosine similarity for ranking |
| `003_vectordb.ipynb` | A minimal in-memory vector DB with embed → store → query end-to-end |
| `004_bm25.ipynb` | Lexical search via a from-scratch `BM25Index` (TF-IDF with the BM25 weighting) |
| `005_hybrid.ipynb` | Combines dense (embeddings) and sparse (BM25) retrieval into a hybrid agentic search |
| `report.md` | The corpus all notebooks query against |

Requires a `VOYAGE_API_KEY` in `.env` for the embedding-based notebooks. Theory notes (cosine similarity, BM25 background) are in [`../../NOTES.md`](../../NOTES.md).
