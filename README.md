# Telegram Lead Autopilot Demo

Public, sanitized proof for a private Telegram-first lead-hunting workflow. It shows how a bot can rank incoming opportunities, choose a safe contact route, and draft a short first message without exposing real clients, real inbox data, live collectors, or production credentials.

This is not a production bot. It is a technical portfolio MVP for showing buyers the architecture behind a private Hermes-style lead autopilot.

## Problem

Small automation studios lose time reading messy boards, checking whether a lead is real, and deciding how to respond. The private system should do that triage continuously. This demo proves the decision layer with fake data:

- normalize leads into a strict schema;
- score budget, freshness, relevance, and contact route;
- reject unsafe or low-value paths;
- produce a compact queue and first-message draft.

## Architecture

```mermaid
flowchart LR
    A["Fake lead sources"] --> B["Pydantic validation"]
    B --> C["Scoring rules"]
    B --> D["Contact routing"]
    C --> E["Ranked Telegram-style queue"]
    D --> E
    E --> F["Outreach draft"]
```

## Run Locally

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
.venv/bin/python -m app.bot_demo status
.venv/bin/python -m app.bot_demo lead L-001
.venv/bin/pytest -q
.venv/bin/ruff check .
```

## Sample Output

```text
Demo /status
found: 6
qualified: 3
email_ready: 1
marketplace_ready: 1
manual_required: 1
blocked: 2
potential_budget: $4,700
```

## Safety

The repository uses only generated fake leads. It does not include Telegram tokens, Gmail OAuth files, server paths, live scraping, CAPTCHA bypass, paywall bypass, account creation, or private data.

See [docs/safety.md](docs/safety.md).

## Portfolio Positioning

This demo pairs well with:

- `ai-price-parser-crm-demo`: proof that messy supplier price lists can become structured CRM-ready data;
- `same-day-webflow-proof`: proof of quick landing/Webflow delivery.

Together they show the commercial loop: find relevant work, qualify it safely, respond with a tailored message, then execute a narrow technical proof.
