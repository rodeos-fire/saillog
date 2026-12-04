# === Stage 41: Импорт из JSON ===
# Project: SailLog
import json
import uuid


def _validate_leg(data):
    if not isinstance(data, dict):
        raise ValueError("leg must be a mapping")
    if "start" not in data or "stop" not in data:
        raise ValueError("leg must have start and stop")
    if data["start"] is None or data["stop"] is None:
        raise ValueError("leg start and stop must not be null")
    if not isinstance(data["start"], (int, float)) or \
       not isinstance(data["stop"], (int, float)):
        raise ValueError("leg start and stop must be numbers")
    if not isinstance(data["start"], (int, float)) or \
       not isinstance(data["stop"], (int, float)):
        raise ValueError("leg start and stop must be numbers")
    return data["start"], data["stop"]


def parse_legs(raw):
    legs = []
    for entry in raw:
        try:
            start, stop = _validate_leg(entry)
            legs.append((start, stop))
        except (ValueError, TypeError, KeyError) as exc:
            legs.append({"raw": entry, "error": str(exc)})
    return legs


def parse_exit(json_string):
    accepted = []
    rejected = []
    try:
        payload = json.loads(json_string)
    except (ValueError, TypeError) as exc:
        return accepted, rejected, "invalid json: %s" % exc

    if "exits" not in payload or "legs" not in payload:
        return accepted, rejected, "missing required top-level keys"

    for exit in payload["exits"]:
        try:
            if not isinstance(exit, dict):
                raise ValueError("exit must be a mapping")
            if "yacht" not in exit:
                raise ValueError("exit must have a yacht")
            if "route" not in exit:
                raise ValueError("exit must have a route")
            if "wind" not in exit:
                raise ValueError("exit must have a wind")
            if "date" not in exit:
                raise ValueError("exit must have a date")
            exit_id = str(uuid.uuid4())
            accepted.append({
                "id": exit_id,
                "yacht": exit["yacht"],
                "route": exit["route"],
                "wind": exit["wind"],
                "date": exit["date"],
            })
        except (ValueError, TypeError) as exc:
            rejected.append({"raw": exit, "error": str(exc)})

    for leg in payload["legs"]:
        try:
            start, stop = _validate_leg(leg)
            accepted.append({
                "kind": "leg",
                "start": start,
                "stop": stop,
            })
        except (ValueError, TypeError, KeyError) as exc:
            rejected.append({"raw": leg, "error": str(exc)})

    return accepted, rejected, None


def load_from_json(json_string):
    accepted, rejected, error = parse_exit(json_string)
    if error is not None:
        raise ValueError(error)
    return accepted, rejected
