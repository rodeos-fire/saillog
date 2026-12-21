# === Stage 74: Проверка целостности ===
# Project: SailLog
"""SailLog: data integrity checks and simple auto-repair helpers."""

from datetime import date, datetime


class SailLogError(Exception):
    """Raised when a log entry fails integrity validation."""


def validate_date(value):
    """Return a normalized date object or raise SailLogError."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            try:
                return datetime.strptime(value, "%d.%m.%Y").date()
            except ValueError:
                raise SailLogError("Invalid date format: %r" % value)
    raise SailLogError("Date must be str, date, or datetime: %r" % (value,))


def validate_yacht(value):
    """Return a normalized yacht identifier string."""
    if value is None or value == "":
        return None
    if not isinstance(value, str):
        raise SailLogError("Yacht identifier must be a string: %r" % (value,))
    return value.strip().upper()


def validate_wind(value):
    """Return a normalized wind speed as a non-negative float."""
    if value is None:
        return None
    try:
        speed = float(value)
    except (TypeError, ValueError):
        raise SailLogError("Wind speed must be numeric: %r" % (value,))
    if speed < 0:
        raise SailLogError("Wind speed cannot be negative: %r" % (value,))
    return speed


class SailingTrip:
    """A single sailing trip with basic integrity validation."""

    def __init__(self, yacht, route, wind, date):
        self.yacht = validate_yacht(yacht)
        self.route = (route or "").strip()
        self.wind = validate_wind(wind)
        self.date = validate_date(date)

    def repair(self):
        """Apply simple automatic fixes and return a report of changes."""
        report = []
        if self.yacht is None:
            self.yacht = "UNKNOWN"
            report.append("yacht set to UNKNOWN")
        if self.route == "":
            self.route = "Not specified"
            report.append("route set to 'Not specified'")
        if self.wind is None:
            self.wind = 0.0
            report.append("wind set to 0.0")
        return report


def repair_trip(trip):
    """Return a list describing the repairs applied to a trip."""
    return trip.repair()
