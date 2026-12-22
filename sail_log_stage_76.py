# === Stage 76: Кэш отчётов ===
# Project: SailLog
from datetime import date


class Cache:
    def __init__(self):
        self._store = {}

    def get(self, key):
        return self._store.get(key)

    def set(self, key, value):
        self._store[key] = value

    def invalidate(self, key):
        self._store.pop(key, None)


class CacheKey:
    def __init__(self, yacht, route, wind, start, end):
        self.yacht = yacht
        self.route = route
        self.wind = wind
        self.start = start
        self.end = end

    def __repr__(self):
        return (
            "CacheKey(yacht=%r, route=%r, wind=%r, start=%r, end=%r)"
            % (self.yacht, self.route, self.wind, self.start, self.end)
        )


def build_key(yacht, route, wind, start, end):
    return CacheKey(yacht, route, wind, start, end)


def compute_trip_report(cache, yacht, route, wind, start, end):
    key = build_key(yacht, route, wind, start, end)
    cached = cache.get(key)
    if cached is not None:
        return cached
    report = _heavy_report(yacht, route, wind, start, end)
    cache.set(key, report)
    return report


def invalidate_trip_report(cache, yacht, route, wind, start, end):
    cache.invalidate(build_key(yacht, route, wind, start, end))


def _heavy_report(yacht, route, wind, start, end):
    days = (end - start).days
    legs = days * 2
    distance = days * 40
    avg_speed = distance / days
    return {
        "yacht": yacht,
        "route": route,
        "wind": wind,
        "start": start,
        "end": end,
        "legs": legs,
        "distance": distance,
        "avg_speed": round(avg_speed, 1),
    }
