# === Stage 37: Что требует внимания ===
# Project: SailLog
from datetime import datetime


class AttentionReport:
    def __init__(self, entries, now=None):
        self.entries = entries
        self.now = now or datetime.now()

    def _as_date(self, value):
        if isinstance(value, str):
            return datetime.fromisoformat(value.replace(" ", "T"))
        return value

    def find_overdue(self):
        overdue = []
        for entry in self.entries:
            date = self._as_date(entry.get("date"))
            if date is None:
                continue
            if date < self.now:
                overdue.append({
                    "id": entry.get("id"),
                    "type": "overdue",
                    "date": date.isoformat(),
                    "due": date.isoformat(),
                })
        return overdue

    def find_stuck(self):
        stuck = []
        for entry in self.entries:
            wind = entry.get("wind")
            leg = entry.get("leg")
            if wind is not None and leg is not None and wind.get("direction") == leg:
                stuck.append({
                    "id": entry.get("id"),
                    "type": "stuck",
                    "wind": wind.get("direction"),
                    "leg": leg,
                })
        return stuck

    def find_incomplete(self):
        incomplete = []
        for entry in self.entries:
            missing = []
            for field in ("yacht", "route", "wind", "date"):
                if not entry.get(field):
                    missing.append(field)
            if missing:
                incomplete.append({
                    "id": entry.get("id"),
                    "type": "incomplete",
                    "missing": missing,
                })
        return incomplete

    def build(self):
        return {
            "overdue": self.find_overdue(),
            "stuck": self.find_stuck(),
            "incomplete": self.find_incomplete(),
        }


def summarize(entries, now=None):
    return AttentionReport(entries, now).build()
