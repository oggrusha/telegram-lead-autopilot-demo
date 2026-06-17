from app.dashboard import build_dashboard
from app.fake_sources import load_fake_leads
from app.lead_scoring import score_leads


def test_dashboard_counters_are_correct() -> None:
    leads = load_fake_leads("examples/fake_leads.json")
    scored = score_leads(leads)

    dashboard = build_dashboard(scored)

    assert dashboard["found"] == 6
    assert dashboard["qualified"] == 3
    assert dashboard["email_ready"] == 1
    assert dashboard["marketplace_ready"] == 1
    assert dashboard["manual_required"] == 1
    assert dashboard["blocked"] == 2
    assert dashboard["potential_budget"] == 4700
