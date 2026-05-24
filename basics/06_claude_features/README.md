# 06 — Claude Features

Claude-specific capabilities beyond plain text generation.

| Notebook | What it covers |
| --- | --- |
| `001_thinking.ipynb` | Extended thinking with `thinking_budget`, including the redacted-thinking magic string |
| `002_images.ipynb` | Vision: sending base64-encoded images as content blocks for analysis |
| `003_citations.ipynb` | Document citations — Claude returns spans of the source that back each claim |
| `005_caching.ipynb` | Prompt caching on a large (~6k token) system prompt to cut cost and latency on repeated calls |
| `006_code_execution.ipynb` | The server-side code-execution tool with the Files API (CSV / PDF / PNG uploads) |
| `files/` | Sample inputs: PDFs, CSVs, and images used by the vision, citations, and code-execution notebooks |

The code-execution notebook needs the `code-execution-2025-08-25` and `files-api-2025-04-14` beta headers, which it sets on the client directly.
