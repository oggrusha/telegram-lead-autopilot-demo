from app.contact_strategy import classify_contact_route
from app.models import Lead, RouteKind


def test_fake_example_emails_are_blocked() -> None:
    lead = Lead(
        id="L-200",
        title="Parser job",
        source="demo",
        budget=500,
        age_hours=2,
        description="Parse Excel",
        contact_email="manual-review@example.com",
    )

    route = classify_contact_route(lead)

    assert route.kind is RouteKind.NO_ROUTE
    assert "placeholder" in route.reason


def test_captcha_login_paywall_route_is_blocked() -> None:
    lead = Lead(
        id="L-201",
        title="Webflow task",
        source="demo",
        budget=600,
        age_hours=2,
        description="Apply after captcha and paid subscription",
        contact_url="https://market.test/apply",
        risk_flags=["captcha", "paywall"],
    )

    route = classify_contact_route(lead)

    assert route.kind is RouteKind.BLOCKED_PAID_OR_CAPTCHA


def test_marketplace_apply_route_is_classified() -> None:
    lead = Lead(
        id="L-202",
        title="Landing page build",
        source="demo_market",
        budget=800,
        age_hours=6,
        description="Public marketplace task",
        marketplace_url="https://market.test/task/202",
    )

    route = classify_contact_route(lead)

    assert route.kind is RouteKind.MARKETPLACE_APPLY
