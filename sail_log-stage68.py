# === Stage 68: Повторяющиеся напоминания ===
# Project: SailLog
import calendar
from datetime import datetime, timedelta


def _parse_date(value):
    """Normalize a date string into a datetime object."""
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        return datetime.strptime(value, "%Y-%m-%d")
    raise ValueError("Unsupported date format")


def _add_recurring(dates, target):
    """Return the first date strictly after target from a sorted list."""
    for date in dates:
        if date > target:
            return date
    return None


def _add_daily(target, count):
    return _add_recurring(
        [target + timedelta(days=d) for d in range(1, count + 1)], target
    )


def _add_weekly(target, count):
    return _add_recurring(
        [target + timedelta(weeks=w) for w in range(1, count + 1)], target
    )


def _add_monthly(target, count):
    return _add_recurring(
        [
            target + timedelta(days=365 * m // 12)
            for m in range(1, count + 1)
        ],
        target,
    )


def next_occurrence(schedule, base_date, now=None):
    """Compute the next reminder date for a recurring schedule.

    schedule: one of 'daily', 'weekly', 'monthly'
    base_date: datetime the recurrence starts from
    now: optional datetime; defaults to base_date
    """
    if now is None:
        now = base_date
    next_date = _parse_date(base_date) if isinstance(base_date, str) else base_date
    if now > next_date:
        next_date = now
    if schedule == "daily":
        return _add_daily(next_date, 1)
    if schedule == "weekly":
        return _add_weekly(next_date, 1)
    if schedule == "monthly":
        return _add_monthly(next_date, 1)
    raise ValueError("Unknown schedule: %s" % schedule)


def add_months(date, months):
    """Add a number of calendar months to a date, clamping the day."""
    day = date.day
    target_month = date.month - 1 + months
    year = date.year + target_month // 12
    month = target_month % 12 + 1
    last_day = calendar.monthrange(year, month)[1]
    new_day = min(day, last_day)
    return datetime(year, month, new_day, date.hour, date.minute, date.second)


def next_occurrence_monthly(date, months=1):
    """Return the next monthly occurrence counting full calendar months."""
    return _add_recurring(
        [add_months(date, m) for m in range(1, months + 1)], date
    )
