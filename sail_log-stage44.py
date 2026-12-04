# === Stage 44: Сохранение в файл ===
# Project: SailLog
import json
import os
import tempfile
from datetime import datetime


DEFAULT_STATE_FILE = "saillog_state.json"


def load_state(path=DEFAULT_STATE_FILE):
    """Load the SailLog state from a JSON file.

    Returns an empty state structure if the file does not exist or
    contains invalid data.
    """
    if not os.path.exists(path):
        return {"yachts": {}, "sailings": [], "guffs": []}
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (json.JSONDecodeError, OSError):
        return {"yachts": {}, "sailings": [], "guffs": []}
    data.setdefault("yachts", {})
    data.setdefault("sailings", [])
    data.setdefault("guffs", [])
    return data


def save_state_atomic(state, path=DEFAULT_STATE_FILE):
    """Write the SailLog state to a JSON file atomically.

    The data is first written to a temporary file in the same directory.
    Once the write is complete and flushed, the temporary file is renamed
    over the target file, which guarantees the target is never left in a
    partially written state.
    """
    directory = os.path.dirname(os.path.abspath(path)) or "."
    suffix = os.path.splitext(os.path.basename(path))[1]
    fd, tmp_path = tempfile.mkstemp(prefix=".saillog_", suffix=suffix, dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            json.dump(state, tmp_file, ensure_ascii=False, indent=2)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.replace(tmp_path, path)
    except Exception:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


if __name__ == "__main__":
    sample = {
        "yachts": {"windrider": {"name": "Windrider", "length": 8.0}},
        "sailings": [
            {
                "id": "s1",
                "yacht": "windrider",
                "route": "Bay -> Harbor",
                "wind": "NE",
                "date": "2024-01-01",
            }
        ],
        "guffs": [{"id": "g1", "sailing": "s1", "point": "departure", "wind": "NE"}],
    }
    save_state_atomic(sample)
    print("Saved state to", DEFAULT_STATE_FILE)
    print(load_state())
