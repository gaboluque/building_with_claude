# 01 — Accessing the Claude API

First contact with the Anthropic API: the shape of a request, the conversation loop, and the knobs that change how Claude responds.

| Notebook | What it covers |
| --- | --- |
| `001_requests.ipynb` | The minimum viable `messages.create` call and multi-turn conversation flow |
| `002_system_prompt.ipynb` | Using a system prompt to set role and behaviour separately from user turns |
| `003_temperature.ipynb` | How `temperature` changes determinism vs. creativity of responses |
| `004_streaming.ipynb` | Token streaming with `client.messages.stream` and event handling |
| `005_controlling_output.ipynb` | `max_tokens`, `stop_sequences`, and assistant-message prefilling to shape output |

All notebooks use Sonnet (`claude-sonnet-4-6` / `claude-sonnet-4-0`) and import the shared helpers from `../../helpers.py`.
