# === Stage 45: Загрузка из файла ===
# Project: SailLog
import json
from datetime import datetime


class SailLogError(Exception):
    """Raised when the log file is missing or damaged."""


class SailLogState:
    """Represents the persistent state loaded from a file."""

    def __init__(self, cruises, gybes, crew):
        self.cruises = cruises
        self.gybes = gybes
        self.crew = crew

    def to_dict(self):
        return {
            "cruises": self.cruises,
            "gybes": self.gybes,
            "crew": self.crew,
        }

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise SailLogError("State file must contain a JSON object")
        return cls(
            cruises=data.get("cruises", []),
            gybes=data.get("gybes", []),
            crew=data.get("crew", []),
        )


def load_state(path):
    """Load state from a JSON file, tolerating missing or damaged files."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            raw = handle.read()
    except FileNotFoundError:
        return SailLogState(cruises=[], gybes=[], crew=[])

    try:
        data = json.loads(raw)
        state = SailLogState.from_dict(data)
    except (json.JSONDecodeError, SailLogError) as error:
        raise SailLogError(f"Failed to parse state file {path!r}: {error}")
    return state


def save_state(path, state):
    """Write state to a JSON file, overwriting any previous content."""
    text = json.dumps(state.to_dict(), indent=2, ensure_ascii=False)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
