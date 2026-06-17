# Safety Boundaries

This repository is a public demo. It intentionally does not contain production automation.

- No real Telegram token.
- No Gmail OAuth token, `token.json`, or `credentials.json`.
- No live Gmail API calls.
- No real leads, client emails, private messages, or scraped personal data.
- No CAPTCHA bypass, paywall bypass, or account creation automation.
- No production server IPs, paths, logs, SQLite databases, cookies, browser sessions, or credentials.
- No live scraping in tests.

The private Hermes bot can use the same shape of scoring and review logic, but production credentials and live collectors must stay outside this public repository.

