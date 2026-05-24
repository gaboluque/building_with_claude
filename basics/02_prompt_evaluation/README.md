# 02 — Prompt Evaluation

Turning "this prompt feels better" into a measurable signal. Build a dataset, generate completions, and score them with a model-based grader so prompt iteration becomes a real loop.

| Notebook | What it covers |
| --- | --- |
| `001_prompt_evals.ipynb` | Generates a synthetic eval dataset (AWS-related tasks producing Python / JSON / Regex output) |
| `001_prompt_evals_fns.ipynb` | Adds the runner: pipes each dataset row through the model and collects outputs |
| `001_prompt_evals_grader.ipynb` | Adds a Claude-based grader that scores each completion against the task |
| `001_prompt_evals_complete.ipynb` | The end-to-end version: dataset → run → grade → aggregate |
| `dataset.json` | Saved dataset produced by the generator step |

Uses `claude-haiku-4-5` to keep eval cost low. The same pattern is reused in module 03 to drive prompt-engineering iterations.
