# === Stage 48: Отчёт в Markdown ===
# Project: SailLog
# saillog/report/markdown_export.py
# Self-contained Markdown report exporter for SailLog.
# Uses only the standard library.

from datetime import date

# SailLog identifiers.
VESSEL = "vessel"
ROUTE = "route"
WIND = "wind"
DATE = "date"
SAIL = "sail"

# Markdown table identifiers.
HEADER = "# SailLog Report"
SUBHEADER = "## Sails"
ROW_LABEL = "Sail"
CELL_VESSEL = "Vessel"
CELL_ROUTE = "Route"
CELL_WIND = "Wind"
CELL_DATE = "Date"


def _to_markdown_date(value):
    """Convert a date or date-like value to a Markdown-friendly string."""
    try:
        return value.strftime("%Y-%m-%d")
    except AttributeError:
        return str(value)


def render_sail_row(sail):
    """Render a single sail entry as a Markdown table row."""
    cells = [
        str(sail.get(SAIL, "")),
        str(sail.get(VESSEL, "")),
        str(sail.get(ROUTE, "")),
        str(sail.get(WIND, "")),
        _to_markdown_date(sail.get(DATE, "")),
    ]
    return "| " + " | ".join(cells) + " |"


def render_sails_table(sails):
    """Render the sails as a Markdown table with a header row."""
    lines = [
        SUBHEADER,
        "| " + ROW_LABEL + " | " + CELL_VESSEL + " | " + CELL_ROUTE + " | " + CELL_WIND + " | " + CELL_DATE + " |",
        "| " + " | ".join(["---"] * len(cells for cells in [[ROW_LABEL, CELL_VESSEL, CELL_ROUTE, CELL_WIND, CELL_DATE]])) + " |",
    ]
    for sail in sails:
        lines.append(render_sail_row(sail))
    return "\n".join(lines)


def render_report(sails):
    """Render the full Markdown report from a list of sail entries."""
    lines = [HEADER, ""]
    lines.append(render_sails_table(sails))
    return "\n".join(lines) + "\n"


def export_to_markdown(sails):
    """Export the report and return the Markdown string."""
    return render_report(sails)
