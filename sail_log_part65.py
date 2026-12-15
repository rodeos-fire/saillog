# === Stage 65: Шаблоны записей ===
# Project: SailLog
from datetime import date

class Voyage:
    def __init__(self, yacht, route, wind, departure):
        self.yacht = yacht
        self.route = route
        self.wind = wind
        self.departure = departure

    def summary(self):
        return f"{self.yacht} sailed {self.route} on {self.departure} in {self.wind}."

class CrewMember:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def __str__(self):
        return f"{self.name} ({self.role})"

class Gage:
    def __init__(self, name, crew):
        self.name = name
        self.crew = crew

    def members(self):
        return ", ".join(str(m) for m in self.crew)

class SailingTrip:
    def __init__(self, yacht):
        self.yacht = yacht
        self.voyages = []

    def record(self, voyage):
        self.voyages.append(voyage)

    def report(self):
        for voyage in self.voyages:
            print(voyage.summary())

def make_voyage(voyage, yacht, route, wind, departure):
    return Voyage(yacht, route, wind, departure)

def make_voyage_with_crew(voyage, crew):
    return Voyage(voyage.yacht, voyage.route, voyage.wind, voyage.departure)

def build_trip(yacht, crew):
    trip = SailingTrip(yacht)
    crew = [CrewMember(name, role) for name, role in crew]
    trip.record(make_voyage_with_crew(make_voyage(
        Voyage("Rigatono", "Baltic", "NW", date(2024, 6, 15)), crew)))
    return trip

if __name__ == "__main__":
    trip = build_trip("Rigatono", [("Anna", "Skipper"), ("Ivan", "Helmsman")])
    trip.report()
    print("Crew:", trip.voyages[0].crew.members())
