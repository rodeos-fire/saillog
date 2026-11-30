# === Stage 34: Календарная сетка ===
# Project: SailLog
import calendar

MONTH_NAMES = {
    1: "January", 2: "February", 3: "March", 4: "April",
    5: "May", 6: "June", 7: "July", 8: "August", 9: "September",
    10: "October", 11: "November", 12: "December",
}


def render_gale_grid(year, month):
    calendar.month(year, month)
    lines = [f"{MONTH_NAMES[month]} {year}"]
    for day in range(1, calendar.monthrange(year, month)[1] + 1):
        lines.append(f"  {day:2d}  <gale entry>")
    return "\n".join(lines)


def find_gales(gales, year, month):
    selected = []
    for gale in gales:
        gale_date = gale["date"]
        if (
            gale_date.year == year
            and gale_date.month == month
        ):
            selected.append(gale)
    return selected
