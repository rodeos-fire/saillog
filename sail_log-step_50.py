# === Stage 50: Табличный вывод ===
# Project: SailLog
from typing import Iterable, Sequence, TypeVar

T = TypeVar("T")


def truncate(value: str, limit: int) -> str:
    if limit <= 0:
        return ""
    return value if len(value) <= limit else value[: limit - 1] + "…"


def format_row(row: Sequence[str], widths: Sequence[int]) -> str:
    cells = [truncate(str(cell), width) for cell, width in zip(row, widths)]
    return " | ".join(cell.ljust(width) for cell, width in zip(cells, widths))


def render_table(headers: Sequence[str], rows: Iterable[Sequence[T]]) -> str:
    columns: list[str] = list(headers)
    for row in rows:
        for cell in row:
            if cell not in columns:
                columns.append(cell)

    widths = [len(col) for col in columns]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(cell))

    widths = [max(width, 3) for width in widths]

    lines: list[str] = [format_row(columns, widths)]
    lines.append("  ".join("-" * width for width in widths))
    for row in rows:
        lines.append(format_row(row, widths))
    return "\n".join(lines)
