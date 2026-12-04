# === Stage 42: Экспорт в CSV ===
# Project: SailLog
import csv
import io
from saillog_sailings import SailSailing
from saillog_galss import SailSailingGals


def sailing_to_csv_row(sailing: SailSailing) -> list:
    """Return a single CSV row for one sailing.

    Columns: id, yacht, route, wind_direction, wind_speed, date
    """
    return [
        str(sailing.id),
        sailing.yacht,
        sailing.route,
        sailing.wind_direction,
        sailing.wind_speed,
        sailing.date,
    ]


def gals_to_csv_row(gal: SailSailingGals) -> list:
    """Return a single CSV row for one gal.

    Columns: id, sailing_id, start_time, end_time, wind_direction, wind_speed
    """
    return [
        str(gal.id),
        gal.sailing_id,
        gal.start_time,
        gal.end_time,
        gal.wind_direction,
        gal.wind_speed,
    ]


def export_sailings_to_csv(sailings) -> str:
    """Export a list of sailings (with gals) to a CSV string.

    Uses csv and io.StringIO with proper quoting and escaping.
    """
    buffer = io.StringIO()
    writer = csv.writer(buffer)

    writer.writerow([
        "id", "yacht", "route",
        "wind_direction", "wind_speed", "date",
    ])

    for sailing in sailings:
        writer.writerow(sailing_to_csv_row(sailing))

        gals = sailing.gals
        if gals:
            header = [
                "id", "sailing_id", "start_time",
                "end_time", "wind_direction", "wind_speed",
            ]
            writer.writerow(header)

            for gal in gals:
                writer.writerow(gals_to_csv_row(gal))

    return buffer.getvalue()
