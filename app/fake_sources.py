from __future__ import annotations

import json
from pathlib import Path

from app.models import Lead


def load_fake_leads(path: str | Path) -> list[Lead]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return [Lead.model_validate(item) for item in payload]

