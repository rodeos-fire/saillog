# === Stage 72: Тесты граничных случаев ===
# Project: SailLog
import datetime

class SailLogError(Exception):
    pass

def parse_date(value):
    if not isinstance(value, str):
        raise SailLogError("date must be a string")
    value = value.strip()
    if not value:
        raise SailLogError("empty date")
    try:
        return datetime.date.fromisoformat(value)
    except ValueError:
        raise SailLogError("invalid date: %r" % value)

def validate_boat(value):
    if not isinstance(value, str):
        raise SailLogError("boat must be a string")
    if not value.strip():
        raise SailLogError("empty boat")
    return value.strip()

def validate_route(value):
    if not isinstance(value, str):
        raise SailLogError("route must be a string")
    return value

def validate_wind(value):
    if not isinstance(value, str):
        raise SailLogError("wind must be a string")
    value = value.strip()
    if not value:
        raise SailLogError("empty wind")
    return value

def validate_gale(value):
    if not isinstance(value, str):
        raise SailLogError("gale must be a string")
    return value

class SailSailboat:
    def __init__(self, boat, route, wind, date):
        self.boat = validate_boat(boat)
        self.route = validate_route(route)
        self.wind = validate_wind(wind)
        self.date = parse_date(date)

    def add_gale(self, gale):
        self.gales.append(validate_gale(gale))

    def to_dict(self):
        return {
            "boat": self.boat,
            "route": self.route,
            "wind": self.wind,
            "date": self.date.isoformat(),
            "gales": list(self.gales),
        }

class SailLog:
    def __init__(self):
        self.boat = None
        self.route = None
        self.wind = None
        self.date = None
        self.gales = []

    def load(self, boat, route, wind, date):
        self.boat = validate_boat(boat)
        self.route = validate_route(route)
        self.wind = validate_wind(wind)
        self.date = parse_date(date)

    def add_gale(self, gale):
        self.gales.append(validate_gale(gale))

    def to_dict(self):
        return {
            "boat": self.boat,
            "route": self.route,
            "wind": self.wind,
            "date": self.date.isoformat() if self.date else None,
            "gales": list(self.gales),
        }

def _make_sailboat(boat, route, wind, date):
    return SailSailboat(boat, route, wind, date)

def _make_log(boat, route, wind, date):
    log = SailLog()
    log.load(boat, route, wind, date)
    return log

def test_parse_date_valid():
    assert parse_date("2024-05-01") == datetime.date(2024, 5, 1)

def test_parse_date_empty():
    try:
        parse_date("")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_parse_date_whitespace():
    try:
        parse_date("   ")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_parse_date_invalid():
    try:
        parse_date("2024-13-01")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_parse_date_wrong_type():
    try:
        parse_date(12345)
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_parse_date_long():
    result = parse_date("2024-05-01" + "0" * 100000)
    assert isinstance(result, datetime.date)

def test_validate_boat_empty():
    try:
        validate_boat("   ")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_validate_boat_long():
    assert validate_boat("Y" * 100000) == "Y" * 100000

def test_validate_wind_empty():
    try:
        validate_wind("")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_validate_route_long():
    assert validate_route("R" * 100000) == "R" * 100000

def test_validate_gale_empty():
    try:
        validate_gale("   ")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_make_sailboat_bad_date():
    try:
        _make_sailboat("Boat", "Route", "Wind", "not-a-date")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_make_sailboat_empty_date():
    try:
        _make_sailboat("Boat", "Route", "Wind", "")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_make_sailboat_bad_boat():
    try:
        _make_sailboat("", "Route", "Wind", "2024-05-01")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_make_log_bad_date():
    try:
        _make_log("Boat", "Route", "Wind", "15-05-2024")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

def test_make_log_empty_boat():
    try:
        _make_log("   ", "Route", "Wind", "2024-05-01")
    except SailLogError:
        return
    raise AssertionError("expected SailLogError")

if __name__ == "__main__":
    test_parse_date_valid()
    test_parse_date_empty()
    test_parse_date_whitespace()
    test_parse_date_invalid()
    test_parse_date_wrong_type()
    test_parse_date_long()
    test_validate_boat_empty()
    test_validate_boat_long()
    test_validate_wind_empty()
    test_validate_route_long()
    test_validate_gale_empty()
    test_make_sailboat_bad_date()
    test_make_sailboat_empty_date()
    test_make_sailboat_bad_boat()
    test_make_log_bad_date()
    test_make_log_empty_boat()
    print("All tests passed")
