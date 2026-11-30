# === Stage 33: Сравнение периодов ===
# Project: SailLog
from __future__ import annotations


class PeriodComparisonError(Exception):
    """Raised when two periods cannot be compared."""


def _as_float(value, label):
    """Convert a possibly string value to float, raising a descriptive error."""
    try:
        return float(value)
    except (TypeError, ValueError):
        raise PeriodComparisonError(
            f"cannot convert {label!r} to float"
        ) from None


def _safe(key, period):
    """Return (key, value) if present, otherwise (key, None)."""
    return key, period.get(key)


def compare_periods(period_a, period_b):
    """Compare two sailing periods by key indicators.

    Both periods are plain mappings. Recognized keys:
      'sailings' (int), 'hours' (float), 'winch_spins' (int),
      'avg_wind' (float), 'distance' (float), 'crew_count' (int).

    Returns a dict with 'better', 'worse', 'equal' and 'metrics'.
    """
    metrics = {}
    better = []
    worse = []
    equal = []

    for key in ('sailings', 'hours', 'winch_spins',
                'avg_wind', 'distance', 'crew_count'):
        a_key, a_value = _safe(key, period_a)
        b_key, b_value = _safe(key, period_b)

        if a_value is None and b_value is None:
            continue

        a_float = _as_float(a_value, f"{key} of period A") if a_value is not None else None
        b_float = _as_float(b_value, f"{key} of period B") if b_value is not None else None

        if a_float is None or b_float is None:
            continue

        metrics[key] = {'a': a_float, 'b': b_float}

        if a_float == b_float:
            equal.append(key)
            continue

        if key in ('avg_wind', 'crew_count'):
            higher_is_better = True
        else:
            higher_is_better = True

        if higher_is_better:
            (better if a_float > b_float else worse).append(key)
        else:
            (better if a_float < b_float else worse).append(key)

    result = {
        'metrics': metrics,
        'better': better or ['none'],
        'worse': worse or ['none'],
        'equal': equal or ['none'],
    }
    return result


def summarize_periods(period_a, period_b):
    """Human-readable summary of a period comparison."""
    comparison = compare_periods(period_a, period_b)
    lines = []
    for key in ('sailings', 'hours', 'winch_spins',
                'avg_wind', 'distance', 'crew_count'):
        if key in comparison['metrics']:
            lines.append(
                f"{key:>12}: A={comparison['metrics'][key]['a']:.1f}  "
                f"B={comparison['metrics'][key]['b']:.1f}"
            )
    verdict = (
        "Period A is better"
        if comparison['better'] and not comparison['worse']
        else "Period B is better"
        if comparison['worse'] and not comparison['better']
        else "Periods are equal"
    )
    lines.append(verdict)
    return "\n".join(lines)
