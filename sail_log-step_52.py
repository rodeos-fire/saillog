# === Stage 52: Цветной вывод ===
# Project: SailLog
import os
import sys

_ANSI_RESET = "\033[0m"
_ANSI_BOLD = "\033[1m"
_ANSI_RED = "\033[31m"
_ANSI_GREEN = "\033[32m"
_ANSI_YELLOW = "\033[33m"
_ANSI_BLUE = "\033[34m"
_ANSI_CYAN = "\033[36m"
_ANSI_MAGENTA = "\033[35m"
_ANSI_WHITE = "\033[37m"


def colors_enabled():
    """Return True when ANSI colors should be used in the output."""
    if os.environ.get("NO_COLOR") is not None:
        return False
    if os.environ.get("TERM") == "dumb":
        return False
    return sys.stdout.isatty()


def colorize(text, color, bold=False):
    """Wrap text with ANSI escape codes when colors are enabled."""
    if not colors_enabled():
        return text
    prefix = _ANSI_BOLD if bold else ""
    return f"{prefix}{color}{text}{_ANSI_RESET}"


def style_yacht(name):
    return colorize(f"Yacht: {name}", _ANSI_CYAN, bold=True)


def style_route(route):
    return colorize(f"Route: {route}", _ANSI_GREEN)


def style_wind(wind):
    return colorize(f"Wind: {wind}", _ANSI_YELLOW)


def style_date(date):
    return colorize(f"Date: {date}", _ANSI_MAGENTA, bold=True)


def style_sail_type(sail_type):
    return colorize(f"Sail type: {sail_type}", _ANSI_BLUE)


def style_summary(summary):
    return colorize(f"Summary: {summary}", _ANSI_WHITE, bold=True)


def print_sail_out(log):
    header = colorize("SAIL LOG ENTRY", _ANSI_BOLD + _ANSI_CYAN)
    print(header)
    print(style_yacht(log.yacht))
    print(style_route(log.route))
    print(style_wind(log.wind))
    print(style_date(log.date))
    print(style_sail_type(log.sail_type))
    print(style_summary(log.summary))


if __name__ == "__main__":
    demo = type(
        "SailOut", (),
        dict(yacht="WindStar", route="Open water, NW", wind="12 knots, NW",
             date="2024-06-15", sail_type="Genoa", summary="Smooth run"),
    )()
    print_sail_out(demo)
