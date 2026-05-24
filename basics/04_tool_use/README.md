# 04 — Tool Use

Letting Claude call functions. Covers the request/response shape for tools, running the tool loop until the model is done, streaming partial tool inputs, and using Anthropic's server-side tools.

| Notebook | What it covers |
| --- | --- |
| `001_tools.ipynb` | Defines custom tools (e.g. `add_duration_to_datetime`) with JSON schemas and runs the full `tool_use` → `tool_result` loop |
| `002_tool_streaming.ipynb` | Streams the tool input as it is generated, using `client.messages.stream` and tool-input deltas |
| `003_web_search.ipynb` | Uses Anthropic's server-side `web_search_20250305` tool with `allowed_domains` for scoped lookups |

Best practices captured in [`../../NOTES.md`](../../NOTES.md): descriptive argument names, input validation, and meaningful error messages so Claude can retry intelligently.
