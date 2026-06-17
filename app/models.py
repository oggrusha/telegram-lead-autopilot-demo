from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field, HttpUrl


class RouteKind(StrEnum):
    EMAIL_SENDABLE = "email_sendable"
    PUBLIC_CONTACT_FORM = "public_contact_form"
    MARKETPLACE_APPLY = "marketplace_apply"
    MANUAL_LOGIN_REQUIRED = "manual_login_required"
    BLOCKED_PAID_OR_CAPTCHA = "blocked_paid_or_captcha"
    NO_ROUTE = "no_route"


class Lead(BaseModel):
    id: str
    title: str
    source: str
    description: str
    budget: float | None = None
    age_hours: float = 0
    contact_email: str | None = None
    contact_url: HttpUrl | None = None
    marketplace_url: HttpUrl | None = None
    requires_login: bool = False
    risk_flags: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)


class ContactRoute(BaseModel):
    kind: RouteKind
    target: str | None = None
    reason: str


class ScoredLead(BaseModel):
    lead: Lead
    score: int
    qualified: bool
    reasons: list[str]
    route: ContactRoute


class Dashboard(BaseModel):
    found: int
    qualified: int
    email_ready: int
    marketplace_ready: int
    manual_required: int
    blocked: int
    potential_budget: float
    top_leads: list[ScoredLead]

