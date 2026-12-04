# === Stage 43: Импорт из CSV ===
# Project: SailLog
from csv import DictReader, StringIO


class WindDirection:
    """Beaufort-like wind direction as degrees, normalized to [0, 360)."""

    __slots__ = ("value",)

    def __init__(self, degrees):
        self.value = degrees % 360

    def __repr__(self):
        return f"WindDirection({self.value})"


class Course:
    """Route description with optional leg points."""

    __slots__ = ("name", "legs")

    def __init__(self, name, legs=None):
        self.name = name
        self.legs = list(legs) if legs else []

    def __repr__(self):
        return f"Course({self.name!r}, legs={len(self.legs)})"


class SailingTrip:
    """A single sailing outing."""

    __slots__ = ("yacht", "course", "wind", "date")

    def __init__(self, yacht, course, wind, date):
        self.yacht = yacht
        self.course = course
        self.wind = wind
        self.date = date

    def __repr__(self):
        return (
            f"SailingTrip(yacht={self.yacht!r}, "
            f"course={self.course!r}, wind={self.wind!r}, date={self.date!r})"
        )


def _coerce_wind(raw):
    if raw is None or raw == "":
        return None
    try:
        return WindDirection(int(raw))
    except ValueError:
        return None


def parse_csv_line(line):
    """Parse one CSV record, skipping blank lines.

    Column names are matched case-insensitively and ignoring spaces, so a
    header like ``"Yacht Name"`` matches a row key ``"yacht"``.
    """
    if not line.strip():
        return None

    reader = DictReader(StringIO(line))
    field_map = {}
    for field_name in reader.fieldnames or []:
        if field_name is None:
            continue
        key = field_name.strip().lower().replace(" ", "")
        field_map[key] = field_name

    record = {
        "yacht": (reader.fieldnames or [])[0] if "yacht" in field_map else None,
        "course": (reader.fieldnames or [])[1] if "course" in field_map else None,
        "wind": (reader.fieldnames or [])[2] if "wind" in field_map else None,
        "date": (reader.fieldnames or [])[3] if "date" in field_map else None,
    }

    for field_name in reader.fieldnames or []:
        if field_name is None:
            continue
        key = field_map[field_name]
        if key not in ("yacht", "course", "wind", "date"):
            continue
        raw = reader.fieldnames or []
        value = next((row.get(field_name) for row in reader), None)
        record[key] = _coerce_wind(value) if key == "wind" else value

    return SailingTrip(
        yacht=record["yacht"],
        course=Course(record["course"]),
        wind=record["wind"],
        date=record["date"],
    )


def parse_csv(text):
    """Parse a full CSV block into a list of :class:`SailingTrip`.

    Blank lines are ignored and the header row is used for column
    matching. Returns an empty list when the input has no data rows.
    """
    trips = []
    first = True
    for raw_line in text.splitlines():
        if not raw_line.strip():
            continue
        if first:
            first = False
            continue
        trip = parse_csv_line(raw_line)
        if trip is not None:
            trips.append(trip)
    return trips
