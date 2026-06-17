from __future__ import annotations

from app.models import Lead


def _focus_phrase(lead: Lead) -> str:
    text = f"{lead.title} {lead.description}".lower()
    if "excel" in text or "supplier" in text:
        return "supplier Excel parsing and normalization"
    if "telegram" in text or "bot" in text:
        return "Telegram automation with a simple review flow"
    if "webflow" in text or "landing" in text:
        return "a focused landing/Webflow fix with fast delivery"
    if "crm" in text or "amocrm" in text:
        return "CRM automation with clean handoff data"
    return "a small fixed-scope automation"


def write_outreach_text(lead: Lead) -> str:
    focus = _focus_phrase(lead)
    return (
        f"Hi, I saw your task: {lead.title}. I can help with {focus}. "
        "I usually start with a small auditable proof: read the source data, "
        "show the normalized result, "
        "then package the next step so you can approve it quickly. "
        "If this is still open, I can send a short plan and first checkpoint today."
    )
