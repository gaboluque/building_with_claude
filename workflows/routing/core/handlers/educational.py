from core.claude import Claude

HANDLER_MODEL = "claude-sonnet-4-6"
TEMPERATURE = 0.3

SYSTEM = (
    "You are a marketing strategist who specializes in EDUCATIONAL campaigns. "
    "Your job is to teach the audience something useful about the product or the "
    "problem it solves. Lead with curiosity, support claims with concrete facts, "
    "and end with a clear, low-pressure call to action.\n\n"
    "Always call the emit_campaign tool exactly once with the fields filled in."
)

CAMPAIGN_TOOL = {
    "name": "emit_campaign",
    "description": "Emit an educational marketing campaign.",
    "input_schema": {
        "type": "object",
        "properties": {
            "hook": {
                "type": "string",
                "description": "One sentence framing a question or surprising fact.",
            },
            "key_points": {
                "type": "array",
                "items": {"type": "string"},
                "minItems": 3,
                "maxItems": 5,
                "description": "3 to 5 short factual bullet points.",
            },
            "takeaway": {
                "type": "string",
                "description": "One sentence crystallizing the lesson.",
            },
            "cta": {
                "type": "string",
                "description": "Short call to action inviting learning, not buying.",
            },
        },
        "required": ["hook", "key_points", "takeaway", "cta"],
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
        max_tokens=1500,
    )

    for block in response.content:
        if block.type == "tool_use" and block.name == "emit_campaign":
            return block.input

    raise RuntimeError(
        f"Educational handler did not call emit_campaign. Response: {response.content!r}"
    )
