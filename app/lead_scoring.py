from __future__ import annotations

from app.contact_strategy import choose_contact_route
from app.models import Lead, RouteKind, ScoredLead

HIGH_INTENT_KEYWORDS = {
    "automation",
    "api",
    "crm",
    "amocrm",
    "telegram",
    "bot",
    "parser",
    "excel",
    "word",
    "pdf",
    "webflow",
    "shopify",
    "landing",
    "supplier",
}


def score_lead(lead: Lead) -> ScoredLead:
    score = 0
    reasons: list[str] = []
    route = choose_contact_route(lead)

    if lead.budget is not None:
        if lead.budget >= 1500:
            score += 30
            reasons.append("strong budget")
        elif lead.budget >= 500:
            score += 20
            reasons.append("visible budget")
        elif lead.budget >= 100:
            score += 10
            reasons.append("small visible budget")

    if lead.age_hours <= 24:
        score += 25
        reasons.append("fresh lead")
    elif lead.age_hours <= 72:
        score += 15
        reasons.append("recent lead")
    elif lead.age_hours <= 168:
        score += 5
        reasons.append("not stale")
    else:
        score -= 35
        reasons.append("stale")

    haystack = f"{lead.title} {lead.description} {' '.join(lead.tags)}".lower()
    keyword_hits = sorted(keyword for keyword in HIGH_INTENT_KEYWORDS if keyword in haystack)
    if keyword_hits:
        score += 25
        reasons.append("matches " + ", ".join(keyword_hits[:5]))

    match route.kind:
        case RouteKind.EMAIL_SENDABLE:
            score += 20
            reasons.append("direct email route")
        case RouteKind.PUBLIC_CONTACT_FORM | RouteKind.MARKETPLACE_APPLY:
            score += 15
            reasons.append("clear apply route")
        case RouteKind.MANUAL_LOGIN_REQUIRED:
            score += 5
            reasons.append("manual login route")
        case RouteKind.BLOCKED_PAID_OR_CAPTCHA:
            score -= 50
            reasons.append("blocked route")
        case RouteKind.NO_ROUTE:
            score -= 40
            reasons.append("no safe contact route")

    risk_flags = {flag.strip().lower() for flag in lead.risk_flags}
    if {"captcha", "paywall", "scam"} & risk_flags:
        score -= 30
        reasons.append("unsafe or low-quality risk flag")

    score = max(0, min(100, score))
    qualified = score >= 70 and route.kind not in {
        RouteKind.BLOCKED_PAID_OR_CAPTCHA,
        RouteKind.NO_ROUTE,
    }
    return ScoredLead(lead=lead, score=score, qualified=qualified, reasons=reasons, route=route)


def score_leads(leads: list[Lead]) -> list[ScoredLead]:
    return sorted((score_lead(lead) for lead in leads), key=lambda item: item.score, reverse=True)
