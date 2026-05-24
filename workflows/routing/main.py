import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Load the repo-root .env regardless of where the script is invoked from.
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

# Make `core` importable when run as `python workflows/routing/main.py`.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from core.claude import Claude  # noqa: E402
from core.chat import Chat  # noqa: E402
from core.cli import Cli  # noqa: E402


def main() -> None:
    api_key = os.getenv("ANTHROPIC_API_KEY", "")
    assert api_key, "ANTHROPIC_API_KEY is empty. Update the repo-root .env."

    # The handlers and router each pick their own model — this default
    # is only used if a call site omits `model=`.
    default_model = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")

    claude = Claude(model=default_model)
    chat = Chat(claude=claude)
    cli = Cli(chat=chat)
    cli.run()


if __name__ == "__main__":
    main()
