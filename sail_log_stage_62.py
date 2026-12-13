# === Stage 62: Справка по командам ===
# Project: SailLog
"""SailLog help and examples module.

Provides command references with usage examples for the SailLog
sailing log application. Covers exits, legs, wind, and crew entities.
"""

HELP_TEXT = (
    "SailLog - Sailing Log: Exits, Legs, Wind, and Crew\n"
    "==================================================\n\n"
    "COMMANDS\n"
    "--------\n"
    "list       List all exits in the log\n"
    "leg        List all legs for a specific exit\n"
    "wind       Show wind data for a specific exit\n"
    "crew       Display crew members for a specific exit\n"
    "help       Show this help message\n"
    "quit       Exit the application\n\n"
    "EXAMPLES\n"
    "---------\n"
    "list\n"
    "leg sail-2024-001\n"
    "wind sail-2024-001\n"
    "crew sail-2024-001\n"
    "quit\n"
)


def format_command(command):
    """Return a formatted command string with its example usage."""
    examples = {
        "list": "list",
        "leg": "leg <exit_id>",
        "wind": "wind <exit_id>",
        "crew": "crew <exit_id>",
        "help": "help",
        "quit": "quit",
    }
    return f"  {command:<10} -> {examples.get(command, command)}"


def print_help():
    """Print the help text to the console."""
    print(HELP_TEXT)
    print("\n" + "-" * 40)
    print("Available commands:")
    for command in ["list", "leg", "wind", "crew", "help", "quit"]:
        print(format_command(command))
    print("-" * 40)
