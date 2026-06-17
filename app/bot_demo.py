from __future__ import annotations

import argparse
import os
from pathlib import Path

from app.dashboard import build_dashboard
from app.fake_sources import load_fake_leads
from app.outreach_writer import write_outreach_text

DEFAULT_LEADS_FILE = Path("examples/fake_leads.json")


def render_daily_report(leads_file: str | Path = DEFAULT_LEADS_FILE) -> str:
    leads = load_fake_leads(leads_file)
    dashboard = build_dashboard(leads)
    lines = [
        "Demo /status",
        f"found: {dashboard['found']}",
        f"qualified: {dashboard['qualified']}",
        f"email_ready: {dashboard['email_ready']}",
        f"marketplace_ready: {dashboard['marketplace_ready']}",
        f"manual_required: {dashboard['manual_required']}",
        f"blocked: {dashboard['blocked']}",
        f"potential_budget: ${dashboard['potential_budget']:,.0f}",
        "",
        "Demo /queue",
    ]
    for item in dashboard["top_leads"]:
        lines.append(
            f"- {item.lead.id}: {item.score}/100 | {item.route.kind} | {item.lead.title}"
        )
    return "\n".join(lines)


def render_lead(lead_id: str, leads_file: str | Path = DEFAULT_LEADS_FILE) -> str:
    leads = load_fake_leads(leads_file)
    dashboard = build_dashboard(leads, top_n=len(leads))
    for item in dashboard["top_leads"]:
        if item.lead.id == lead_id:
            return "\n".join(
                [
                    f"{item.lead.id} | {item.score}/100 | {item.route.kind}",
                    item.lead.title,
                    "Reasons: " + "; ".join(item.reasons),
                    "Route: " + (item.route.target or item.route.reason),
                    "",
                    "Outreach:",
                    write_outreach_text(item.lead),
                ]
            )
    raise SystemExit(f"Unknown fake lead id: {lead_id}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the sanitized Telegram lead autopilot demo.")
    parser.add_argument("command", choices=["status", "queue", "lead"], help="demo command")
    parser.add_argument("lead_id", nargs="?", help="fake lead id for the lead command")
    parser.add_argument(
        "--file",
        default=os.getenv("DEMO_LEADS_FILE", str(DEFAULT_LEADS_FILE)),
        help="path to fake leads JSON",
    )
    args = parser.parse_args()

    if args.command in {"status", "queue"}:
        print(render_daily_report(args.file))
        return

    if not args.lead_id:
        raise SystemExit("lead command requires a fake lead id, for example L-001")
    print(render_lead(args.lead_id, args.file))


if __name__ == "__main__":
    main()
