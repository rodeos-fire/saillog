# === Stage 40: Экспорт в JSON ===
# Project: SailLog
from __future__ import annotations


def _to_serializable(value) -> str:
    if isinstance(value, dict):
        return {str(k): _to_serializable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_to_serializable(v) for v in value]
    if isinstance(value, set):
        return sorted(_to_serializable(v) for v in value)
    if isinstance(value, (bool, int, float)):
        return value
    if value is None:
        return None
    if isinstance(value, str):
        return value
    return str(value)


def saillog_to_json(record, *, indent=2, sort_keys=True, ensure_ascii=False):
    """Serialize a SailLog sailing record into a JSON string with indentation
    and optional key sorting.

    :param record: dict-like object with 'yacht', 'route', 'wind' and 'date'.
    :param indent: number of spaces per indentation level.
    :param sort_keys: whether to sort dictionary keys alphabetically.
    :param ensure_ascii: whether to escape non-ASCII characters.
    :return: a JSON string representation of the record.
    """
    data = _to_serializable(record)
    if not isinstance(data, dict):
        raise TypeError("SailLog record must be a mapping of sail data")
    return json.dumps(data, indent=indent, sort_keys=sort_keys,
                      ensure_ascii=ensure_ascii)


def saillog_from_json(text, *, sort_keys=False):
    """Parse a JSON string produced by saillog_to_json back into a dict.

    :param text: the JSON string to decode.
    :param sort_keys: whether to sort dictionary keys on decode.
    :return: a dict representation of the sail record.
    """
    return json.loads(text, object_pairs_hook=lambda pairs: dict(pairs,
                                                                  sort_keys=sort_keys))


if __name__ == "__main__":
    sample = {
        "yacht": "Windward",
        "route": "Port to Bight",
        "wind": {"direction": "NE", "speed_knots": 12, "gusts": 18},
        "date": "2024-06-14",
        "crew": ["skipper", "mate", "trimmer"],
    }

    exported = saillog_to_json(sample, indent=2, sort_keys=True)
    print(exported)

    restored = saillog_from_json(exported, sort_keys=True)
    print(restored)
