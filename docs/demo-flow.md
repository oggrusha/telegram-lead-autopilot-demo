# Demo Flow

Run the local proof:

```bash
python -m app.bot_demo status
python -m app.bot_demo queue
python -m app.bot_demo lead L-001
```

Expected proof points:

1. The bot finds six fake leads.
2. Three are qualified.
3. Unsafe CAPTCHA/paywall leads are blocked.
4. One email-ready lead receives a concise draft text.
5. One marketplace lead and one login-required lead are routed separately.

This is enough for a buyer to understand the private Hermes workflow without exposing private infrastructure.

