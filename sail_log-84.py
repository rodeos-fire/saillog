# === Stage 84: Самопроверка ===
# Project: SailLog
from datetime import date, time, datetime

class SailingTrip:
    def __init__(self, yacht, route, wind, day):
        self.yacht = yacht
        self.route = route
        self.wind = wind
        self.day = day

class Leg:
    def __init__(self, start, end, wind, leg_type):
        self.start = start
        self.end = end
        self.wind = wind
        self.leg_type = leg_type

    def duration(self):
        return self.end - self.start

    def describe(self):
        return f"{self.leg_type}: {self.start} -> {self.end} at {self.wind} knots"

class SailLog:
    def __init__(self):
        self.trips = []

    def add_trip(self, trip):
        self.trips.append(trip)

    def add_leg(self, trip, leg):
        trip.add_leg(leg)

    def total_legs(self):
        return sum(len(getattr(t, "legs", [])) for t in self.trips)

    def report(self):
        lines = ["SailLog report"]
        lines.append(f"Trips: {len(self.trips)}")
        lines.append(f"Total legs: {self.total_legs()}")
        for trip in self.trips:
            lines.append(f"Yacht {trip.yacht} on {trip.day}")
        return "\n".join(lines)

def validate_trip(trip):
    if not trip.yacht:
        raise ValueError("yacht is empty")
    if not trip.day:
        raise ValueError("day is empty")
    if not 0 <= trip.wind <= 40:
        raise ValueError("wind out of range")

def sample_data():
    return SailLog()
