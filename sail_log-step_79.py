# === Stage 79: Обработка ошибок верхнего уровня ===
# Project: SailLog
def log_event(event_type, yacht, route, wind, date, **context):
    """Record a sailing event with top-level error handling and exit codes."""
    EXIT_OK = 0
    EXIT_BAD_INPUT = 1
    EXIT_MISSING_DATA = 2
    EXIT_IO_ERROR = 3

    if not yacht:
        print_error("Missing yacht identifier.")
        return EXIT_BAD_INPUT

    try:
        record = {
            "event": event_type,
            "yacht": yacht,
            "route": route or "not specified",
            "wind": wind or "not specified",
            "date": date,
            "context": context,
        }
        if not record["date"]:
            print_error("Missing date for event.")
            return EXIT_MISSING_DATA
        with open("saillog_events.json", "a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
        print_success(f"Logged {event_type} for {yacht} on {date}.")
        return EXIT_OK
    except OSError as exc:
        print_error(f"Could not write log: {exc}")
        return EXIT_IO_ERROR
    except (TypeError, ValueError) as exc:
        print_error(f"Invalid data: {exc}")
        return EXIT_BAD_INPUT


def print_error(message):
    print(f"ERROR: {message}", file=sys.stderr)


def print_success(message):
    print(f"OK: {message}")


if __name__ == "__main__":
    exit_code = log_event("departure", "Mistral", "North Passage", "12 knots", "2025-03-14")
    raise SystemExit(exit_code)
