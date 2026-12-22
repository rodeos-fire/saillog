# === Stage 77: Индексы по полям ===
# Project: SailLog
class SailEntry:
    def __init__(self, yacht, route, wind, date):
        self.yacht = yacht
        self.route = route
        self.wind = wind
        self.date = date


class SailLog:
    def __init__(self):
        self.entries = []
        self._yacht_index = {}
        self._route_index = {}

    def add(self, yacht, route, wind, date):
        entry = SailEntry(yacht, route, wind, date)
        self.entries.append(entry)
        self._yacht_index.setdefault(yacht, []).append(entry)
        self._route_index.setdefault(route, []).append(entry)

    def search_yacht(self, yacht):
        return list(self._yacht_index.get(yacht, ()))

    def search_route(self, route):
        return list(self._route_index.get(route, ()))
