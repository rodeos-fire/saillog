# === Stage 35: Ключевые метрики ===
# Project: SailLog
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Iterable


@dataclass(frozen=True)
class Wind:
    direction: str
    speed_knots: float


@dataclass(frozen=True)
class Route:
    name: str


@dataclass(frozen=True)
class SailingTrip:
    yacht: str
    route: Route
    wind: Wind
    date: date


@dataclass(frozen=True)
class Leg:
    name: str
    start: str
    end: str
    distance_nm: float
    trip: SailingTrip


def mean_speed(legs: Iterable[Leg]) -> float:
    if not legs:
        return 0.0
    total_distance = sum(leg.distance_nm for leg in legs)
    total_time_hours = sum(_leg_hours(leg) for leg in legs)
    if total_time_hours <= 0:
        return 0.0
    return total_distance / total_time_hours


def _leg_hours(leg: Leg) -> float:
    return leg.distance_nm / max(mean_speed([leg]), 1e-9)


def average_wind_speed(legs: Iterable[Leg]) -> float:
    speeds = [leg.wind.speed_knots for leg in legs]
    return sum(speeds) / len(speeds) if speeds else 0.0


def dominant_wind_direction(legs: Iterable[Leg]) -> str:
    counts: dict[str, int] = {}
    for leg in legs:
        counts[leg.wind.direction] = counts.get(leg.wind.direction, 0) + 1
    return max(counts, key=counts.get) if counts else ""


def project_metrics(legs: Iterable[Leg]) -> dict[str, object]:
    return {
        "legs": len(list(legs)),
        "mean_speed_knots": mean_speed(legs),
        "average_wind_speed_knots": average_wind_speed(legs),
        "dominant_wind_direction": dominant_wind_direction(legs),
    }


def format_metrics(metrics: dict[str, object]) -> str:
    lines = [
        "SailLog Project Metrics",
        "-" * 24,
        f"Legs:                 {metrics['legs']}",
        f"Mean speed:           {metrics['mean_speed_knots']:.2f} knots",
        f"Average wind:         {metrics['average_wind_speed_knots']:.2f} knots",
        f"Dominant wind:        {metrics['dominant_wind_direction']}",
        "",
    ]
    return "\n".join(lines)


def print_metrics(legs: Iterable[Leg]) -> None:
    print(format_metrics(project_metrics(legs)))
