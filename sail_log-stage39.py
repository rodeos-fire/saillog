# === Stage 39: Сериализация ===
# Project: SailLog
VERSION = 1


def serialize_sail(sail):
    """Serialize a sail (with its legs) into a version-tagged dictionary."""
    if VERSION != 1:
        raise ValueError(f"Unsupported serialization version {VERSION}")
    legs = [serialize_leg(leg) for leg in sail.get("legs", [])]
    return {
        "version": VERSION,
        "type": "sail",
        "yacht": sail.get("yacht"),
        "route": sail.get("route"),
        "wind": sail.get("wind"),
        "date": sail.get("date"),
        "legs": legs,
    }


def serialize_leg(leg):
    """Serialize a single leg into a version-tagged dictionary."""
    if VERSION != 1:
        raise ValueError(f"Unsupported serialization version {VERSION}")
    return {
        "version": VERSION,
        "type": "leg",
        "start": leg.get("start"),
        "end": leg.get("end"),
        "points": leg.get("points"),
        "points_of_sail": leg.get("points_of_sail"),
        "wind": leg.get("wind"),
        "hours": leg.get("hours"),
    }


def deserialize_sail(data):
    """Reconstruct a sail from a serialized dictionary."""
    if data.get("version") != VERSION:
        raise ValueError(f"Unsupported serialization version {data.get('version')}")
    if data.get("type") != "sail":
        raise ValueError("Expected a sail payload")
    legs = [deserialize_leg(leg) for leg in data.get("legs", [])]
    return {
        "yacht": data.get("yacht"),
        "route": data.get("route"),
        "wind": data.get("wind"),
        "date": data.get("date"),
        "legs": legs,
    }


def deserialize_leg(leg_data):
    """Reconstruct a single leg from a serialized dictionary."""
    if leg_data.get("version") != VERSION:
        raise ValueError(f"Unsupported serialization version {leg_data.get('version')}")
    if leg_data.get("type") != "leg":
        raise ValueError("Expected a leg payload")
    return {
        "start": leg_data.get("start"),
        "end": leg_data.get("end"),
        "points": leg_data.get("points"),
        "points_of_sail": leg_data.get("points_of_sail"),
        "wind": leg_data.get("wind"),
        "hours": leg_data.get("hours"),
    }
