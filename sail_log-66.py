# === Stage 66: Пошаговый ввод ===
# Project: SailLog
from datetime import date


def collect_new_cruise(record, yacht_options, route_options, wind_options):
    while True:
        try:
            yacht = prompt_choice("yacht", record, yacht_options)
            route = prompt_choice("route", record, route_options)
            wind = prompt_choice("wind", record, wind_options)
            entry_date = prompt_date("entry_date", record)
        except ValueError:
            continue
        record["yacht"] = yacht
        record["route"] = route
        record["wind"] = wind
        record["entry_date"] = entry_date
        return record


def prompt_choice(field_name, record, options):
    print("Available %s:" % field_name)
    for index, value in enumerate(options, start=1):
        print("  %d. %s" % (index, value))
    while True:
        raw = input("Select %s: " % field_name)
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1]
        print("Invalid selection. Try again.")


def prompt_date(field_name, record):
    while True:
        raw = input("Enter date (YYYY-MM-DD): ")
        try:
            return date.fromisoformat(raw)
        except ValueError:
            print("Invalid date. Try again.")
