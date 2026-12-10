# === Stage 55: Настройки из окружения ===
# Project: SailLog
import os
import json
from datetime import date


PROJECT_PREFIX = "SAILLOG"
SETTINGS_FILENAME = "settings.json"


def _load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def _dump_json(path, data):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def _prefix(name):
    return f"{PROJECT_PREFIX}_{name.upper()}"


def load_settings():
    settings_path = os.path.join(
        os.environ.get("SAILLOG_HOME", "."), SETTINGS_FILENAME
    )
    if not os.path.exists(settings_path):
        return {}
    raw = _load_json(settings_path)
    return {key: raw[key] for key in raw if _prefix(key) in os.environ}


def get_yacht(name):
    value = os.environ.get(_prefix("yacht"))
    return value or "unknown"


def get_route(name):
    value = os.environ.get(_prefix("route"))
    return value or "local waters"


def get_wind_direction(name):
    value = os.environ.get(_prefix("wind_direction"))
    return value or "unknown"


def get_wind_speed(name):
    value = os.environ.get(_prefix("wind_speed"))
    return value or 0.0


def get_start_date(name):
    value = os.environ.get(_prefix("start_date"))
    if not value:
        return date.today()
    parts = value.split("-")
    if len(parts) != 3:
        return date.today()
    year, month, day = (int(part) for part in parts)
    return date(year, month, day)


def get_enable_wind_speed_filter(name):
    value = os.environ.get(_prefix("enable_wind_speed_filter"))
    return value is not None and value.strip().lower() in {"1", "true", "yes", "on"}


def save_settings(settings):
    settings_path = os.path.join(
        os.environ.get("SAILLOG_HOME", "."), SETTINGS_FILENAME
    )
    _dump_json(settings_path, settings)


def update_setting(key, value):
    home = os.environ.get("SAILLOG_HOME", ".")
    settings_path = os.path.join(home, SETTINGS_FILENAME)
    if not os.path.exists(settings_path):
        data = {}
    else:
        data = _load_json(settings_path)
    data[key] = value
    _dump_json(settings_path, data)
