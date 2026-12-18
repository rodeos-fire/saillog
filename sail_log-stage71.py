# === Stage 71: Тесты запросов ===
# Project: SailLog
from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


@dataclass(frozen=True)
class Wind:
    direction: str
    strength: str

    def __str__(self) -> str:
        return f"{self.direction} {self.strength}"


@dataclass(frozen=True)
class Route:
    name: str
    start: str
    end: str


@dataclass(frozen=True)
class Crew:
    name: str
    role: str


@dataclass(frozen=True)
class SailingTrip:
    yacht: str
    route: Route
    wind: Wind
    date: str


@dataclass(frozen=True)
class Tack:
    id: str
    trip: SailingTrip
    wind: Wind
    start_time: str
    end_time: Optional[str] = None
    crew: Optional[List[Crew]] = field(default_factory=list)


def filter_by_wind(trips: List[Tack], direction: str, strength: str) -> List[Tack]:
    return [t for t in trips if t.wind.direction == direction and t.wind.strength == strength]


def filter_by_yacht(trips: List[Tack], yacht: str) -> List[Tack]:
    return [t for t in trips if t.trip.yacht == yacht]


def filter_by_date_range(trips: List[Tack], start: str, end: str) -> List[Tack]:
    return [t for t in trips if start <= t.trip.date <= end]


def sort_by_date(trips: List[Tack]) -> List[Tack]:
    return sorted(trips, key=lambda t: t.trip.date)


def sort_by_start_time(trips: List[Tack]) -> List[Tack]:
    return sorted(trips, key=lambda t: t.start_time)


def sort_by_wind_strength(trips: List[Tack]) -> List[Tack]:
    return sorted(trips, key=lambda t: t.wind.strength)


def search_by_trip_id(trips: List[Tack], trip_id: str) -> Optional[Tack]:
    for t in trips:
        if t.id == trip_id:
            return t
    return None


def search_by_yacht(trips: List[Tack], yacht: str) -> List[Tack]:
    return [t for t in trips if yacht in t.trip.yacht]


def search_by_route(trips: List[Tack], route_name: str) -> List[Tack]:
    return [t for t in trips if route_name in t.trip.route.name]


def search_by_crew(trips: List[Tack], crew_name: str) -> List[Tack]:
    return [t for t in trips if any(c.name == crew_name for c in t.crew)]


def search_by_wind(trips: List[Tack], direction: str, strength: str) -> List[Tack]:
    return [t for t in trips if t.wind.direction == direction and t.wind.strength == strength]


def filter_sort_search_demo() -> None:
    trips = [
        Tack("T001", SailingTrip("Vega", Route("A", "B", "C"), Wind("NE", "Light"), "2024-01-05"),
             Wind("NE", "Light"), "08:00", "10:00", [Crew("Alice", "Helmsman")]),
        Tack("T002", SailingTrip("Vega", Route("D", "E", "F"), Wind("NW", "Strong"), "2024-01-06"),
             Wind("NW", "Strong"), "09:00", "11:30", [Crew("Bob", "Navigator")]),
        Tack("T003", SailingTrip("Sofia", Route("G", "H", "I"), Wind("SE", "Moderate"), "2024-01-07"),
             Wind("SE", "Moderate"), "07:30", "09:45", [Crew("Alice", "Helmsman"), Crew("Carol", "Cook")]),
    ]
    print(filter_by_wind(trips, "NW", "Strong"))
    print(sort_by_date(trips))
    print(search_by_route(trips, "H"))
    print(search_by_crew(trips, "Alice"))
    print(search_by_trip_id(trips, "T003"))
