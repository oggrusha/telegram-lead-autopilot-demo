from app.models import Lead
from app.outreach_writer import write_outreach_text


def test_outreach_text_avoids_spam_phrases_and_fake_claims() -> None:
    lead = Lead(
        id="L-300",
        title="Need AI parser for supplier Excel files",
        source="demo",
        budget=1200,
        age_hours=4,
        description="Normalize Excel supplier files and connect result to CRM.",
        contact_email="ops@client.test",
    )

    text = write_outreach_text(lead)
    lower = text.lower()

    assert "i hope this email finds you well" not in lower
    assert "fortune 500" not in lower
    assert "guarantee" not in lower
    assert "supplier excel" in lower
    assert len(text) < 700
