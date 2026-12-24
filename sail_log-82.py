# === Stage 82: Вспомогательные функции ===
# Project: SailLog
"""saillog/operations.py: helpers for sail and leg records.

Small standalone module with reusable operations over sail and leg entities.
Only the Python standard library is used. All identifiers, comments and
docstrings are in English.
"""

from datetime import date


def make_sail(hull, route, wind, departure):
    """Build a new sail record.

    Args:
        hull: identifier of the yacht.
        route: name of the route sailed.
        wind: dominant wind direction during the sail.
        departure: date the sail started.

    Returns:
        A dictionary representing the sail record.
    """
    return {
        "hull": hull,
        "route": route,
        "wind": wind,
        "departure": departure,
    }


def sail_hull(sail):
    """Return the hull identifier stored in a sail record."""
    return sail["hull"]


def sail_route(sail):
    """Return the route name stored in a sail record."""
    return sail["route"]


def sail_wind(sail):
    """Return the wind direction stored in a sail record."""
    return sail["wind"]


def sail_departure(sail):
    """Return the departure date stored in a sail record."""
    return sail["departure"]


def add_leg(sail, name, start, end):
    """Attach a leg to a sail record.

    Args:
        sail: the sail record to extend.
        name: identifier of the leg.
        start: date the leg started.
        end: date the leg ended.

    Returns:
        A new sail record with the leg added.
    """
    legs = sail.get("legs", [])
    legs.append({
        "name": name,
        "start": start,
        "end": end,
    })
    return dict(sail, legs=legs)


def leg_name(leg):
    """Return the name stored in a leg record."""
    return leg["name"]


def leg_start(leg):
    """Return the start date stored in a leg record."""
    return leg["start"]


def leg_end(leg):
    """Return the end date stored in a leg record."""
    return leg["end"]


def sail_legs(sail):
    """Return the list of legs attached to a sail record."""
    return sail.get("legs", [])


def sail_days(sail):
    """Compute the number of days the sail lasted.

    Uses the earliest leg start and the latest leg end when legs are
    present, otherwise falls back to the sail departure date.
    """
    legs = sail_legs(sail)
    if legs:
        start = min(leg_start(leg) for leg in legs)
        end = max(leg_end(leg) for leg in legs)
    else:
        start = sail_departure(sail)
        end = sail_departure(sail)
    return (end - start).days


def legs_for_hull(sails, hull):
    """Return all sails belonging to the given hull."""
    return [sail for sail in sails if sail_hull(sail) == hull]


def leg_span_days(leg):
    """Compute the number of days a single leg lasted."""
    return (leg_end(leg) - leg_start(leg)).days
