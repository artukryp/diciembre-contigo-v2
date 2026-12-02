import json
import os
from datetime import datetime, date
from pathlib import Path
from zoneinfo import ZoneInfo

TIMEZONE = ZoneInfo("America/Merida")
START_DATE = date(2026, 12, 1)
TOTAL_DAYS = 24

today = datetime.now(TIMEZONE).date()

available_days = max(
    0,
    min(TOTAL_DAYS, (today - START_DATE).days + 1)
)

surprises = json.loads(os.environ["ADVENT_SURPRISES"])

if len(surprises) != TOTAL_DAYS:
    raise ValueError("Se esperaban 24 sorpresas")

published = surprises[:available_days]

Path("public/sorpresas.json").write_text(
    json.dumps(published, ensure_ascii=False),
    encoding="utf-8"
)

print(f"Published: {available_days}/{TOTAL_DAYS}")