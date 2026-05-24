def render(campaign: dict) -> str:
    lines = [
        "── Serious campaign ──",
        f"Problem:      {campaign.get('problem', '').strip()}",
        f"Solution:     {campaign.get('solution', '').strip()}",
        f"Proof point:  {campaign.get('proof_point', '').strip()}",
        f"CTA:          {campaign.get('cta', '').strip()}",
    ]
    return "\n".join(lines)
