import json
from typing import Optional

from core.claude import Claude
from core.router import route
from core.intent_detector import detect_switch
from core.handlers import HANDLERS
from core.formatters import FORMATTERS


class Chat:
    def __init__(self, claude: Claude):
        self.claude = claude
        self.current_route: Optional[str] = None
        self.original_brief: Optional[str] = None
        self.messages: list[dict] = []

    def _append_assistant_json(self, campaign: dict) -> None:
        self.claude.add_assistant_message(
            self.messages,
            "```json\n" + json.dumps(campaign, indent=2) + "\n```",
        )

    def _generate_and_render(
        self, tone: str
    ) -> tuple[Optional[str], str]:
        handler = HANDLERS[tone]
        formatter = FORMATTERS[tone]
        campaign = handler(self.claude, self.messages)
        self._append_assistant_json(campaign)
        return None, formatter(campaign)

    def process(self, user_message: str) -> tuple[Optional[str], str]:
        # First turn: classify and commit
        if self.current_route is None:
            self.original_brief = user_message
            tone = route(self.claude, user_message)
            self.current_route = tone
            banner = f"[routed to: {tone}]"
            self.claude.add_user_message(self.messages, user_message)
            _, rendered = self._generate_and_render(tone)
            return banner, rendered

        # Subsequent turns: check for switch intent
        intent = detect_switch(
            self.claude, user_message, self.current_route
        )

        if intent["switch"] and intent["new_tone"]:
            new_tone = intent["new_tone"]
            banner = (
                f"[switching to: {new_tone} — keeping original brief, "
                "clearing refinements]"
            )
            self.current_route = new_tone
            self.messages = []
            combined = (
                f"<original_brief>{self.original_brief}</original_brief>\n"
                f"<tone_switch_request>{user_message}</tone_switch_request>"
            )
            self.claude.add_user_message(self.messages, combined)
            _, rendered = self._generate_and_render(new_tone)
            return banner, rendered

        # Refinement: keep route, append, regenerate
        self.claude.add_user_message(self.messages, user_message)
        return self._generate_and_render(self.current_route)
