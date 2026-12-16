# === Stage 67: Напоминания ===
# Project: SailLog
from datetime import date

class VoyageReminder:
    def __init__(self, voyage_id, due_date):
        self.voyage_id = voyage_id
        self.due_date = due_date

    def is_overdue(self, today=None):
        if today is None:
            today = date.today()
        return self.due_date < today

    def is_due_today(self, today=None):
        if today is None:
            today = date.today()
        return self.due_date == today

    def days_until_due(self, today=None):
        if today is None:
            today = date.today()
        return (self.due_date - today).days


def list_overdue_reminders(reminders, today=None):
    if today is None:
        today = date.today()
    return [r for r in reminders if r.is_overdue(today)]


def list_due_today(reminders, today=None):
    if today is None:
        today = date.today()
    return [r for r in reminders if r.is_due_today(today)]


def sort_by_urgency(reminders, today=None):
    if today is None:
        today = date.today()
    return sorted(
        reminders,
        key=lambda r: (
            0 if r.is_overdue(today) else 1,
            (today - r.due_date).days,
        ),
    )
