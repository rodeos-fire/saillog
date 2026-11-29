# === Stage 30: Топ записей ===
# Project: SailLog
import statistics


def top_n_by_field(records, field, n):
    """Return up to n records with the highest value of the given field.

    The comparison field must be numeric across all records. Records are
    returned as a new list, ordered from the best (largest) to the smallest.
    When several records share the same field value they keep their original
    relative order (a stable selection).
    """
    if n <= 0:
        return []

    if not records:
        return []

    values = [record[field] for record in records]
    if any(v is None for v in values):
        raise ValueError("top_n_by_field: comparison field has a missing value")

    if not all(isinstance(v, (int, float)) for v in values):
        raise TypeError("top_n_by_field: comparison field must be numeric")

    if n >= len(records):
        return list(records)

    return sorted(records, key=lambda record: record[field], reverse=True)[:n]


def top_n_by_field_sorted(records, field, n):
    """Like top_n_by_field, but the returned list is sorted ascending."""
    if n <= 0:
        return []
    if not records:
        return []
    values = [record[field] for record in records]
    if any(v is None for v in values):
        raise ValueError("top_n_by_field_sorted: comparison field has a missing value")
    if not all(isinstance(v, (int, float)) for v in values):
        raise TypeError("top_n_by_field_sorted: comparison field must be numeric")
    if n >= len(records):
        return list(records)
    return sorted(records, key=lambda record: record[field], reverse=False)[:n]


def average_field(records, field):
    """Return the arithmetic mean of the given numeric field."""
    if not records:
        return 0.0
    values = [record[field] for record in records]
    if any(v is None for v in values):
        raise ValueError("average_field: comparison field has a missing value")
    if not all(isinstance(v, (int, float)) for v in values):
        raise TypeError("average_field: comparison field must be numeric")
    return statistics.fmean(values)


def median_field(records, field):
    """Return the median of the given numeric field."""
    if not records:
        return 0.0
    values = [record[field] for record in records]
    if any(v is None for v in values):
        raise ValueError("median_field: comparison field has a missing value")
    if not all(isinstance(v, (int, float)) for v in values):
        raise TypeError("median_field: comparison field must be numeric")
    return statistics.median(values)


def extremes_field(records, field):
    """Return a tuple (minimum, maximum) of the given numeric field."""
    if not records:
        return (0.0, 0.0)
    values = [record[field] for record in records]
    if any(v is None for v in values):
        raise ValueError("extremes_field: comparison field has a missing value")
    if not all(isinstance(v, (int, float)) for v in values):
        raise TypeError("extremes_field: comparison field must be numeric")
    return (min(values), max(values))
