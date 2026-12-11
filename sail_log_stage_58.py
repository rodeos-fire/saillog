# === Stage 58: Интерактивное меню ===
# Project: SailLog
SAILLOG_MENU_MODULE = {
    "commands": {
        "new": {
            "title": "Start a new sail-out",
            "fields": ["yacht", "route", "wind", "date"],
        },
        "list": {
            "title": "List all sail-outs",
        },
        "show": {
            "title": "Show details of a sail-out",
            "params": ("index",),
        },
        "wind": {
            "title": "Add wind note to a sail-out",
            "params": ("index", "wind"),
        },
        "exit": {
            "title": "Exit SailLog menu",
        },
    },
    "help_text": (
        "SailLog sail-out menu.\n"
        "Commands: new, list, show, wind, exit.\n"
        "Type 'help' for this message or 'exit' to quit."
    ),
    "field_prompts": {
        "yacht": "Yacht name: ",
        "route": "Route: ",
        "wind": "Wind (e.g. NE 15kn): ",
        "date": "Date (YYYY-MM-DD): ",
    },
    "index_prompt": "Sail-out index: ",
}


def saillog_menu_interactive(sailouts):
    """Run the interactive SailLog sail-out menu.

    sailouts is a dict mapping integer indices to sail-out records.
    Each record is a dict with keys: yacht, route, wind, date.
    The loop reads a command via input, looks it up in the commands
    dictionary, and executes the corresponding action until 'exit'.
    """
    while True:
        if not sailouts:
            print("No sail-outs recorded yet.")
        print("\n" + SailLogMenuModule["help_text"])
        command = input("Command> ").strip().lower()
        if command not in SailLogMenuModule["commands"]:
            print("Unknown command. Type 'help' for available commands.")
            continue
        action = SailLogMenuModule["commands"][command]
        if command == "exit":
            print("Goodbye, sailor.")
            return
        if command == "help":
            print(SailLogMenuModule["help_text"])
            continue
        if command == "new":
            _handle_new_sailout(sailouts)
        elif command == "list":
            _handle_list_sailouts(sailouts)
        elif command == "show":
            _handle_show_sailout(sailouts)
        elif command == "wind":
            _handle_wind_note(sailouts)


def _handle_new_sailout(sailouts):
    """Collect sail-out fields through the field prompts."""
    record = {}
    for field in SailLogMenuModule["commands"]["new"]["fields"]:
        prompt = SailLogMenuModule["field_prompts"][field]
        record[field] = input(prompt).strip()
    sailouts[len(sailouts)] = record
    print("Sail-out recorded.")


def _handle_list_sailouts(sailouts):
    """Print a compact list of all sail-outs."""
    if not sailouts:
        print("No sail-outs to list.")
        return
    for index, record in sailouts.items():
        print(
            "  [{index}] yacht={yacht} route={route} "
            "wind={wind} date={date}".format(
                index=index, **record
            )
        )


def _handle_show_sailout(sailouts):
    """Display the full record for the chosen sail-out index."""
    index = _read_index(sailouts)
    if index not in sailouts:
        print("No sail-out with that index.")
        return
    record = sailouts[index]
    print("Yacht:  " + record["yacht"])
    print("Route:  " + record["route"])
    print("Wind:   " + record["wind"])
    print("Date:   " + record["date"])


def _handle_wind_note(sailouts):
    """Record a wind note for the chosen sail-out index."""
    index = _read_index(sailouts)
    if index not in sailouts:
        print("No sail-out with that index.")
        return
    wind = input(SailLogMenuModule["field_prompts"]["wind"]).strip()
    sailouts[index]["wind"] = wind
    print("Wind note updated.")


def _read_index(sailouts):
    """Read an integer sail-out index from the user."""
    raw = input(SailLogMenuModule["index_prompt"]).strip()
    try:
        return int(raw)
    except ValueError:
        print("Invalid index. Please enter a whole number.")
        return None
