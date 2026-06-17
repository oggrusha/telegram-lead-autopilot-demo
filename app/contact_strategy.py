from __future__ import annotations

from app.models import ContactRoute, Lead, RouteKind

PLACEHOLDER_EMAIL_MARKERS = (
    "example.com",
    "example.org",
    "example.net",
    "manual-review@",
    "placeholder",
    "fake@",
)

BLOCKING_FLAGS = {"captcha", "paywall", "paid-wall", "paid_account", "scam"}


def _clean_flags(lead: Lead) -> set[str]:
    return {flag.strip().lower().replace(" ", "_") for flag in lead.risk_flags}


def _is_placeholder_email(email: str | None) -> bool:
    if not email:
        return False
    normalized = email.strip().lower()
    return any(marker in normalized for marker in PLACEHOLDER_EMAIL_MARKERS)


def classify_contact_route(lead: Lead) -> ContactRoute:
    flags = _clean_flags(lead)

    if _is_placeholder_email(lead.contact_email):
        return ContactRoute(
            kind=RouteKind.NO_ROUTE,
            reason="placeholder email is not a safe delivery route",
        )

    if flags & BLOCKING_FLAGS:
        return ContactRoute(
            kind=RouteKind.BLOCKED_PAID_OR_CAPTCHA,
            reason="blocked because route requires captcha, paywall, or unsafe action",
        )

    if lead.requires_login or "login" in flags:
        target = lead.marketplace_url or lead.contact_url
        return ContactRoute(
            kind=RouteKind.MANUAL_LOGIN_REQUIRED,
            target=str(target) if target else None,
            reason="manual login required before applying",
        )

    if lead.contact_email:
        return ContactRoute(
            kind=RouteKind.EMAIL_SENDABLE,
            target=lead.contact_email,
            reason="public email is available",
        )

    if lead.marketplace_url:
        return ContactRoute(
            kind=RouteKind.MARKETPLACE_APPLY,
            target=str(lead.marketplace_url),
            reason="marketplace apply URL is available",
        )

    if lead.contact_url:
        return ContactRoute(
            kind=RouteKind.PUBLIC_CONTACT_FORM,
            target=str(lead.contact_url),
            reason="public contact form is available",
        )

    return ContactRoute(kind=RouteKind.NO_ROUTE, reason="no public contact or apply route")


choose_contact_route = classify_contact_route
