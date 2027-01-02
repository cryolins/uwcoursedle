import json
from datetime import date
from pathlib import Path

root_path = Path(__file__).resolve().parents[1]
file_path = root_path / "frontend" / "src" / "lib" / "components" / "custom" / "dialogs" / "updated.json"
today = date.today()

start_year = today.year - 1 if today.month < 9 else today.year

meta = {
    "lastUpdated": today.strftime("%b %Y"),
    "academicYear": start_year,
}

with open(file_path, "w", encoding="utf-8") as f:
  json.dump(meta, f, indent=2)