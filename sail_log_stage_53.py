# === Stage 53: Настройки приложения ===
# Project: SailLog
DEFAULT_SETTINGS = {
    "max_boat_length": 20.0,
    "min_wind_speed": 1.0,
    "max_wind_speed": 30.0,
    "min_boat_length": 3.0,
    "max_crew_size": 6,
    "min_crew_size": 1,
    "valid_wind_directions": ["N", "NE", "E", "SE", "S", "SW", "W", "NW", "Calm"],
    "default_wind_direction": "Calm",
    "max_gale_count": 50,
    "max_route_length": 10000.0,
}


def _as_float(value, default):
    try:
        result = float(value)
        if result != result:
            return default
        return result
    except (TypeError, ValueError):
        return default


def _as_int(value, default):
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return default


def _as_float_range(value, low, high, default):
    result = _as_float(value, default)
    if result is None or result < low or result > high:
        return default
    return result


def _as_int_range(value, low, high, default):
    result = _as_int(value, default)
    if result is None or result < low or result > high:
        return default
    return result


def validate_settings(raw_settings):
    settings = dict(DEFAULT_SETTINGS)
    if not isinstance(raw_settings, dict):
        return settings
    for key, raw_value in raw_settings.items():
        if key == "max_boat_length":
            settings[key] = _as_float_range(raw_value, settings["min_boat_length"], settings["max_boat_length"], settings[key])
        elif key == "min_wind_speed":
            settings[key] = _as_float_range(raw_value, 0.0, settings["max_wind_speed"], settings[key])
        elif key == "max_wind_speed":
            settings[key] = _as_float_range(raw_value, settings["min_wind_speed"], 100.0, settings[key])
        elif key == "max_crew_size":
            settings[key] = _as_int_range(raw_value, settings["min_crew_size"], 20, settings[key])
        elif key == "max_gale_count":
            settings[key] = _as_int_range(raw_value, 0, 1000, settings[key])
        elif key == "max_route_length":
            settings[key] = _as_float_range(raw_value, 0.0, 1000000.0, settings[key])
        elif key == "default_wind_direction":
            valid = settings["valid_wind_directions"]
            if raw_value in valid:
                settings[key] = raw_value
        elif key in DEFAULT_SETTINGS:
            settings[key] = raw_value
    return settings


def load_settings(config_path):
    import json
    try:
        with open(config_path, "r", encoding="utf-8") as handle:
            raw = json.load(handle)
    except (OSError, ValueError):
        raw = {}
    return validate_settings(raw)


def build_settings():
    return validate_settings({})


if __name__ == "__main__":
    print(build_settings())
