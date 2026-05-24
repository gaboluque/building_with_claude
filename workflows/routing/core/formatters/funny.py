def render(campaign: dict) -> str:
    lines = [
        "── Funny campaign ──",
        f"Slogan:      {campaign.get('slogan', '').strip()}",
        f"Visual gag:  {campaign.get('visual_gag_concept', '').strip()}",
        f"CTA:         {campaign.get('cta', '').strip()}",
    ]
    return "\n".join(lines)
