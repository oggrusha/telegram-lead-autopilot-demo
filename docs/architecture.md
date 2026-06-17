# Architecture

```mermaid
flowchart TD
    A["Fake source fixtures"] --> B["Pydantic Lead schema"]
    B --> C["Lead scoring"]
    B --> D["Contact route classifier"]
    C --> E["Ranked queue"]
    D --> E
    E --> F["Telegram-style demo renderer"]
    E --> G["Outreach text generator"]
```

The demo keeps each decision auditable:

- source records stay as fake JSON;
- scoring reasons are returned with every lead;
- contact routing blocks placeholder emails, CAPTCHA/paywall routes, and unsafe actions;
- outreach text is generated locally from fake lead data.

