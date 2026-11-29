# === Stage 31: Текстовая гистограмма ===
# Project: SailLog
BLOCK = "█"
GAP = " "


def wind_distribution(wind_values, bucket_size=2):
    """Return list of (bucket_label, bar_length) for wind values."""
    buckets = {}
    for value in wind_values:
        lower = (value // bucket_size) * bucket_size
        upper = lower + bucket_size
        label = f"{lower}-{upper}"
        buckets[label] = buckets.get(label, 0) + 1
    ordered = sorted(buckets.items(), key=lambda item: item[0])
    return ordered


def render_wind_histogram(wind_values, width=60, bucket_size=2):
    """Print wind distribution as a text bar chart of block characters."""
    ordered = wind_distribution(wind_values, bucket_size)
    if not ordered:
        print("No wind values.")
        return
    max_count = max(count for _, count in ordered)
    for label, count in ordered:
        bar_length = int(round(width * count / max_count)) if max_count else 0
        bar = BLOCK * bar_length
        print(f"{label:>10} {bar} {count}")
