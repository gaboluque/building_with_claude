# Routing Workflow — Marketing Campaign Generator

A CLI chat that generates marketing campaign ideas, demonstrating the **routing workflow** pattern from Anthropic's *Building Effective Agents*.

A user types a campaign brief. A small router model (Haiku) classifies the brief's desired tone — one of `educational`, `funny`, `serious` — and dispatches to a tone-specific handler with its own system prompt, temperature, and JSON output shape. A tone-specific formatter renders the result.

The route is **conversation state**: it persists across refinement turns. The router only runs on the first turn. From turn 2 onward, a lightweight intent detector (also Haiku) decides on each turn whether the user is *refining* the current campaign or asking to *switch tone*. Refinements stay on the current handler; switches re-route and reset history (the original brief is preserved).

## What this folder demonstrates

- **Routing pattern** — one classifier + multiple specialized handlers.
- **Model mixing** — Haiku for classification and intent detection, Sonnet for generation.
- **Tools-for-structured-data everywhere** — router, intent detector, and each handler use forced tool calls (`tool_choice`) to guarantee typed output. Newer Sonnet models don't support assistant prefill, so the structured-tool path is the portable choice.
- **Prompt caching** — router and intent-detector system prompts + tool schemas are cache-controlled.
- **Per-tone output shapes** — each tone returns a different JSON skeleton (`hook/key_points/takeaway/cta`, `slogan/visual_gag_concept/cta`, `problem/solution/proof_point/cta`).

## Run

From the repo root:

```bash
python workflows/routing/main.py
```

Requires `ANTHROPIC_API_KEY` in the repo-root `.env`. Uses `anthropic` and `python-dotenv`, both already available repo-wide — no new deps, no separate venv.

## Try it

```
> Explain the science behind cold brew coffee in a campaign
[routed to: educational]
...

> make the takeaway shorter
(refinement — same tone)

> actually let's try a funny angle
[switching to: funny — keeping original brief, clearing refinements]
...
```

## Folder layout

```
workflows/routing/
  main.py
  core/
    claude.py            # Anthropic client wrapper (tool_choice + cache_control aware)
    router.py            # Haiku + select_tone tool
    intent_detector.py   # Haiku + report_intent tool
    chat.py              # turn orchestration, route/brief state, re-route logic
    cli.py               # simple REPL
    handlers/            # per-tone generation
      educational.py
      funny.py
      serious.py
    formatters/          # per-tone rendering
      educational.py
      funny.py
      serious.py
```

## Extending

- Add a tone: drop a handler + formatter, add it to `TONES` in `router.py`, and update the router's system prompt with guidance for the new tone. Intent detector picks it up via the shared `TONES` tuple.
- Add an eval: reuse the patterns from `basics/02_prompt_evaluation/` to score router accuracy on a labeled set of briefs.
