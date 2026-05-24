# Basics

Notebook-based lessons from the course. Each numbered folder corresponds to a course module and builds on the previous one.

| Module                                                                | Topic                                                                  |
|-----------------------------------------------------------------------|------------------------------------------------------------------------|
| [01_accessing_claude_api](01_accessing_claude_api)                    | First requests, system prompts, temperature, streaming, output control |
| [02_prompt_evaluation](02_prompt_evaluation)                          | Building datasets, evaluators, and a grader to measure prompt quality  |
| [03_prompt_engineering_techniques](03_prompt_engineering_techniques)  | Structuring prompts and iterating against the eval from module 02      |
| [04_tool_use](04_tool_use)                                            | Custom tools, streaming tool inputs, server-side web search            |
| [05_rag_agentic_search](05_rag_agentic_search)                        | Chunking, embeddings, vector DB, BM25, hybrid retrieval                |
| [06_claude_features](06_claude_features)                              | Extended thinking, vision, citations, prompt caching, code execution   |

All notebooks expect to be run from inside their folder and import shared helpers via `sys.path.append("../..")` so they can pull `client`, `add_user_message`, `add_assistant_message`, and `text_from_message` from the repo-root `helpers.py`.
