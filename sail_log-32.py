# === Stage 32: Прогноз сроков ===
# Project: SailLog
from datetime import datetime, timedelta


def predict_next_sail_dates(history, lookback_days=30, horizon=6):
    """Predict the next sail dates based on the historical intervals of past sails.

    Args:
        history: An iterable of ``Sail``-like records. Each record must expose an
            ``interval_days`` attribute (or property) representing the number of
            days between this sail and the previous one, and a ``date`` attribute
            holding the most recent sail date.
        lookback_days: Only intervals within this many days are considered valid
            for the prediction.
        horizon: How many future dates to predict.

    Returns:
        A list of ``datetime`` objects representing the predicted next sail dates.
        Returns an empty list when there is not enough valid history.
    """
    valid_intervals = []
    for record in history:
        try:
            interval = record.interval_days
        except AttributeError:
            continue
        if not isinstance(interval, (int, float)) or interval <= 0:
            continue
        if abs((datetime.now() - record.date).days) <= lookback_days:
            valid_intervals.append(interval)

    if len(valid_intervals) < 2:
        return []

    mean_interval = sum(valid_intervals) / len(valid_intervals)
    std_dev = (
        sum((i - mean_interval) ** 2 for i in valid_intervals) / len(valid_intervals)
    ) ** 0.5

    predictions = []
    for record in history:
        base_date = record.date
        if base_date is None:
            continue
        predicted = base_date + timedelta(days=mean_interval)
        for offset in range(1, horizon + 1):
            candidate = predicted + timedelta(days=std_dev * offset)
            if candidate <= datetime.now():
                continue
            predictions.append(candidate)

    return predictions
