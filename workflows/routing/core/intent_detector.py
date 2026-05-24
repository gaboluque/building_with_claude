from core.claude import Claude
from core.router import TONES

DETECTOR_MODEL = "claude-haiku-4-5-20251001"

DETECTOR_SYSTEM = [
    {
        "type": "text",
        "text": (
            "You watch a marketing-campaign chat with a persistent tone. "
            "Given the user's latest message and the current tone, decide whether "
            "the user is asking to SWITCH the overall tone, or just REFINE the current campaign.\n\n"
            "Refinements (switch=false): 'make it punchier', 'shorter', 'change the CTA', "
            "'try a different headline', 'use different stats', 'rewrite the slogan'.\n"
            "Switches (switch=true): 'try a funny angle', 'make it serious', 'turn this into "
            "an educational piece', 'pivot to B2B', 'go viral', 'less formal'.\n\n"
            "If switch=true, set new_tone to one of: educational, funny, serious. "
            "If you are unsure, prefer switch=false. Always call report_intent exactly once."
        ),
        "cache_control": {"type": "ephemeral"},
    }
]

INTENT_TOOL = {
    "name": "report_intent",
    "description": "Report whether the latest user message expresses a tone-switch intent.",
    "input_schema": {
        "type": "object",
        "properties": {
            "switch": {
                "type": "boolean",
                "description": "True if the user wants to switch tone; false if it's a refinement.",
            },
            "new_tone": {
                "type": ["string", "null"],
                "enum": [*TONES, None],
                "description": "The new tone if switch=true; null otherwise.",
            },
        },
        "required": ["switch", "new_tone"],
    },
    "cache_control": {"type": "ephemeral"},
}


def detect_switch(
    claude: Claude, latest_user_message: str, current_tone: str
) -> dict:
    user_prompt = (
        f"<current_tone>{current_tone}</current_tone>\n"
        f"<latest_user_message>{latest_user_message}</latest_user_message>"
    )

    response = claude.chat(
        model=DETECTOR_MODEL,
        system=DETECTOR_SYSTEM,
        messages=[{"role": "user", "content": user_prompt}],
        tools=[INTENT_TOOL],
        tool_choice={"type": "tool", "name": "report_intent"},
        temperature=0.0,
        max_tokens=200,
    )

    for block in response.content:
        if block.type == "tool_use" and block.name == "report_intent":
            data = block.input
            switch = bool(data.get("switch"))
            new_tone = data.get("new_tone")
            if switch and new_tone not in TONES:
                return {"switch": False, "new_tone": None}
            return {"switch": switch, "new_tone": new_tone if switch else None}

    return {"switch": False, "new_tone": None}
