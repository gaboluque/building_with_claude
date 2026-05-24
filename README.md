# Building with the Claude API — Course Work

My completed exercises and notes from Anthropic's [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) course.

The course covers everything needed to ship real applications on top of the Anthropic API

## What the course teaches

1. **Accessing the Claude API** — The shape of a request, multi-turn conversations, system prompts, temperature, streaming, and how to control output (stop sequences, max tokens, response prefilling).
2. **Prompt Evaluation** — Building a dataset, writing a grader, and running a structured eval loop so prompt changes are measurable rather than vibes-based.
3. **Prompt Engineering Techniques** — Guidelines vs. steps, structuring context with XML tags, few-shot examples, role prompting, and iterating against an eval.
4. **Tool Use** — Defining tools and JSON schemas, running the tool loop, streaming partial tool inputs, and using server-side tools like web search.
5. **RAG & Agentic Search** — Chunking strategies, embeddings (Voyage), a minimal vector DB, BM25 lexical search, and a hybrid retriever combining both.
6. **Claude Features** — Extended thinking, vision (images & PDFs), citations, prompt caching, and the code-execution tool.
7. **MCP (Model Context Protocol)** — Spinning up an MCP server that exposes documents, tools and prompts, and wiring an MCP client into a CLI chat with the Claude API.

## Beyond the course

- **`workflows/routing/`** — A marketing-campaign generator that demonstrates the **routing workflow** pattern (per Anthropic's *Building Effective Agents*). A Haiku router classifies the brief's tone into `educational | funny | serious` and dispatches to a tone-specific handler with its own system prompt, temperature, and JSON output shape. Route persists across refinement turns; a second Haiku call detects tone-switch intent in natural language.

