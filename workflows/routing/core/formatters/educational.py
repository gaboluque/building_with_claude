def render(campaign: dict) -> str:
    lines = [
        "── Educational campaign ──",
        f"Hook:      {campaign.get('hook', '').strip()}",
        "Key points:",
    ]
    for point in campaign.get("key_points", []):
        lines.append(f"  • {str(point).strip()}")
    lines.append(f"Takeaway:  {campaign.get('takeaway', '').strip()}")
    lines.append(f"CTA:       {campaign.get('cta', '').strip()}")
    return "\n".join(lines)
