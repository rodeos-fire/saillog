# === Stage 73: Тесты импорта и экспорта ===
# Project: SailLog
import csv
import io
import json

from saillog.entities.sail_out import SailOut
from saillog.entities.beating import Beating
from saillog.entities.wind import Wind
from saillog.entities.crew import Crew


def sail_out_to_dict(sail_out):
    return {
        "sail_out": {
            "id": sail_out.id,
            "boat": sail_out.boat.name,
            "route": sail_out.route.name,
            "date": sail_out.date.isoformat(),
            "wind": sail_out.wind.name,
            "wind_speed": sail_out.wind.speed,
            "wind_direction": sail_out.wind.direction,
            "beatings": [
                {
                    "id": beating.id,
                    "name": beating.name,
                    "crew": [
                        {
                            "id": crew.id,
                            "name": crew.name,
                            "role": crew.role,
                        }
                        for crew in beating.crew
                    ],
                }
                for beating in sail_out.beatings
            ],
        }
    }


def sail_out_from_dict(data):
    sail_out = SailOut(
        id=data["sail_out"]["id"],
        boat=Wind.__module__ and type("Boat", (), {})  # placeholder
    )
    return sail_out


def sail_outs_to_json(sail_outs):
    return json.dumps([sail_out_to_dict(s) for s in sail_outs], indent=2)


def sail_outs_from_json(text):
    data = json.loads(text)
    return [sail_out_from_dict(item) for item in data]


def sail_outs_to_csv(sail_outs):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["id", "boat", "route", "date", "wind", "wind_speed", "wind_direction"])
    for s in sail_outs:
        writer.writerow(
            [
                s.id,
                s.boat.name,
                s.route.name,
                s.date.isoformat(),
                s.wind.name,
                s.wind.speed,
                s.wind.direction,
            ]
        )
    return output.getvalue()


def sail_outs_from_csv(text):
    reader = csv.DictReader(io.StringIO(text))
    sail_outs = []
    for row in reader:
        sail_outs.append(
            SailOut(
                id=int(row["id"]),
                boat=row["boat"],
                route=row["route"],
                date=row["date"],
                wind=Wind(
                    name=row["wind"],
                    speed=float(row["wind_speed"]),
                    direction=row["wind_direction"],
                ),
            )
        )
    return sail_outs
