# === Stage 69: Ближайшая неделя ===
# Project: SailLog
from datetime import datetime, timedelta

def group_by_day(sailings, base_date):
    days = {}
    for sailing in sailings:
        date = datetime.strptime(sailing["date"], "%Y-%m-%d").date()
        delta = (date - base_date).days
        if delta < 0:
            continue
        key = base_date + timedelta(days=delta)
        days.setdefault(key, []).append(sailing)
    return sorted(days.items())

def build_week_plan(sailings, base_date):
    grouped = group_by_day(sailings, base_date)
    weeks = {}
    for day, group in grouped:
        week_index = day.isocalendar()[1]
        weeks.setdefault(week_index, []).append(group)
    return weeks

def plan_next_week(sailings, base_date):
    grouped = group_by_day(sailings, base_date)
    weekly = {}
    for day, group in grouped:
        week_index = day.isocalendar()[1]
        weekly.setdefault(week_index, []).append(group)
    current_week = base_date.isocalendar()[1]
    upcoming = [
        (week_index, group)
        for week_index, group in sorted(weekly.items())
        if week_index > current_week
    ]
    return upcoming
