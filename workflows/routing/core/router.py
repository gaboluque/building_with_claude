from core.claude import Claude

ROUTER_MODEL = "claude-haiku-4-5-20251001"

TONES = ("educational", "funny", "serious")

ROUTER_SYSTEM = [
    {
        "type": "text",
        "text": (
            "You are a tone classifier for a marketing-campaign brainstorming assistant. "
            "Read the user's campaign brief and choose exactly one tone from: "
            "educational, funny, serious.\n\n"
            "Guidance:\n"
            "- educational = the brief asks to teach, explain, or inform an audience "
            "(science of X, how Y works, why Z matters).\n"
            "- funny = the brief is consumer-facing, lifestyle, or invites humor, wit, or memeability.\n"
            "- serious = the brief is B2B, enterprise, regulated, or high-stakes (finance, healthcare, security, fleet, CFO, compliance).\n\n"
            "If the brief is ambiguous, favor the tone that best matches the AUDIENCE and STAKES, not surface words. "
            "Always call the select_tone tool exactly once."
        ),
        "cache_control": {"type": "ephemeral"},
    }
]

ROUTE_TOOL = {
    "name": "select_tone",
    "description": "Select the tone that best fits the user's marketing brief.",
    "input_schema": {
        "type": "object",
        "properties": {
            "tone": {
                "type": "string",
                "enum": list(TONES),
                "description": "The single tone that best matches the brief.",
            }
        },
        "required": ["tone"],
    },
    "cache_control": {"type": "ephemeral"},
}


def route(claude: Claude, brief: str) -> str:
    response = claude.chat(
        model=ROUTER_MODEL,
        system=ROUTER_SYSTEM,
        messages=[{"role": "user", "content": brief}],
        tools=[ROUTE_TOOL],
        tool_choice={"type": "tool", "name": "select_tone"},
        temperature=0.0,
        max_tokens=200,
    )

    for block in response.content:
        if block.type == "tool_use" and block.name == "select_tone":
            tone = block.input.get("tone")
            if tone in TONES:
                return tone

    raise RuntimeError(
        f"Router did not return a valid tone. Response: {response.content!r}"
    )
