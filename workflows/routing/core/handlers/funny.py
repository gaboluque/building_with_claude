from core.claude import Claude

HANDLER_MODEL = "claude-sonnet-4-6"
TEMPERATURE = 0.9

SYSTEM = (
    "You are a punchy, irreverent copywriter who specializes in FUNNY campaigns. "
    "Your job is to make people laugh, share, and remember. Aim for a single sharp "
    "slogan, a vivid visual gag the team could storyboard, and a call to action "
    "that keeps the wit going.\n\n"
    "Always call the emit_campaign tool exactly once with the fields filled in."
)

CAMPAIGN_TOOL = {
    "name": "emit_campaign",
    "description": "Emit a funny marketing campaign.",
    "input_schema": {
        "type": "object",
        "properties": {
            "slogan": {
                "type": "string",
                "description": "One short, quotable line (max ~12 words).",
            },
            "visual_gag_concept": {
                "type": "string",
                "description": "1-3 sentences describing a visual or scene that lands the joke.",
            },
            "cta": {
                "type": "string",
                "description": "Short, playful call to action.",
            },
        },
        "required": ["slogan", "visual_gag_concept", "cta"],
    },
}


def generate(claude: Claude, messages: list[dict]) -> dict:
    response = claude.chat(
        model=HANDLER_MODEL,
        system=SYSTEM,
        messages=messages,
        temperature=TEMPERATURE,
        tools=[CAMPAIGN_TOOL],
        tool_choice={"type": "tool", "name": "emit_campaign"},
        max_tokens=1000,
    )

    for block in response.content:
        if block.type == "tool_use" and block.name == "emit_campaign":
            return block.input

    raise RuntimeError(
        f"Funny handler did not call emit_campaign. Response: {response.content!r}"
    )
