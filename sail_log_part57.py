# === Stage 57: Разбор чисел и дат ===
# Project: SailLog
from datetime import date, datetime

class NumberParseError(ValueError):
    def __init__(self, raw, message):
        self.raw = raw
        self.message = message
        super().__init__(f"invalid number: {raw!r} ({message})")

def safe_int(value, default=None):
    if value is None:
        return default
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        raise NumberParseError(value, "not an integer")

def safe_float(value, default=None):
    if value is None:
        return default
    try:
        return float(str(value).strip())
    except (TypeError, ValueError):
        raise NumberParseError(value, "not a number")

class DateParseError(ValueError):
    def __init__(self, raw, message):
        self.raw = raw
        self.message = message
        super().__init__(f"invalid date: {raw!r} ({message})")

def safe_date(value, format="%Y-%m-%d", default=None):
    if value is None:
        return default
    text = str(value).strip()
    for fmt in (format, "%m/%d/%Y", "%d.%m.%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise DateParseError(value, f"unrecognised format (expected {format})")

def safe_datetime(value, format="%Y-%m-%d %H:%M:%S", default=None):
    if value is None:
        return default
    text = str(value).strip()
    for fmt in (format, "%Y-%m-%d %H:%M", "%Y/%m/%d %H:%M:%S"):
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    raise DateParseError(value, f"unrecognised format (expected {format})")
