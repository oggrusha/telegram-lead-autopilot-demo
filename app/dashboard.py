from __future__ import annotations

from app.lead_scoring import score_leads
from app.models import Lead, RouteKind, ScoredLead


def build_dashboard(
    leads_or_scored: list[Lead] | list[ScoredLead],
    top_n: int = 5,
) -> dict[str, object]:
    if leads_or_scored and isinstance(leads_or_scored[0], ScoredLead):
        scored = sorted(leads_or_scored, key=lambda item: item.score, reverse=True)
    else:
        scored = score_leads(leads_or_scored)  # type: ignore[arg-type]
    qualified = [item for item in scored if item.qualified]

    return {
        "found": len(scored),
        "qualified": len(qualified),
        "email_ready": sum(item.route.kind == RouteKind.EMAIL_SENDABLE for item in scored),
        "marketplace_ready": sum(item.route.kind == RouteKind.MARKETPLACE_APPLY for item in scored),
        "manual_required": sum(
            item.route.kind == RouteKind.MANUAL_LOGIN_REQUIRED for item in scored
        ),
        "blocked": sum(item.route.kind == RouteKind.BLOCKED_PAID_OR_CAPTCHA for item in scored),
        "potential_budget": sum(item.lead.budget or 0 for item in qualified),
        "top_leads": scored[:top_n],
    }
