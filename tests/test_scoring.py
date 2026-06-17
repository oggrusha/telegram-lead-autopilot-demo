from app.lead_scoring import score_lead
from app.models import Lead


def test_high_quality_fresh_paid_task_gets_high_score() -> None:
    lead = Lead(
        id="L-100",
        title="Need Telegram bot + CRM parser automation this week",
        source="demo_board",
        budget=1800,
        age_hours=3,
        description="Build API automation, parser, CRM integration, and Telegram workflow.",
        contact_email="ops@client.test",
    )

    scored = score_lead(lead)

    assert scored.score >= 85
    assert scored.qualified is True


def test_old_stale_lead_gets_downranked() -> None:
    lead = Lead(
        id="L-101",
        title="Website edits maybe later",
        source="demo_board",
        budget=150,
        age_hours=24 * 35,
        description="Small unclear task.",
        contact_url="https://client.test/contact",
    )

    scored = score_lead(lead)

    assert scored.score < 70
    assert "stale" in scored.reasons
