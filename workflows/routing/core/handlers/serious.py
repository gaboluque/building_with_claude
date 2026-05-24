from core.claude import Claude

HANDLER_MODEL = "claude-sonnet-4-6"
TEMPERATURE = 0.5

SYSTEM = (
    "You are a B2B marketing strategist who specializes in SERIOUS, high-stakes campaigns "
    "for enterprise, regulated, or financial audiences. Lead with a sharply named problem, "
    "frame the solution in business terms, back it with a concrete proof point, and close "
    "with a low-friction next step suitable for a buying committee.\n\n"
    "Always call the emit_campaign tool exactly once with the fields filled in."
)

CAMPAIGN_TOOL = {
    "name": "emit_campaign",
    "description": "Emit a serious B2B marketing campaign.",
    "input_schema": {
        "type": "object",
        "properties": {
            "problem": {
                "type": "string",
                "description": "One sentence naming the business pain in concrete terms.",
            },
            "solution": {
                "type": "string",
                "description": "1-2 sentences describing the product as the response.",
            },
            "proof_point": {
                "type": "string",
                "description": "One sentence with a specific metric, pilot result, or customer outcome.",
            },
            "cta": {
                "type": "string",
                "description": "Short call to action appropriate for a B2B buyer.",
            },
        },
        "required": ["problem", "solution", "proof_point", "cta"],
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
        max_tokens=1200,
    )

    for block in response.content:
        if block.type == "tool_use" and block.name == "emit_campaign":
            return block.input

    raise RuntimeError(
        f"Serious handler did not call emit_campaign. Response: {response.content!r}"
    )
