# === Stage 75: Замеры производительности ===
# Project: SailLog
import time
from saillog_records import build_demo_records


def benchmark_saillog():
    records = build_demo_records(1000)

    # Search
    start = time.perf_counter()
    for _ in range(20):
        saillog.search_sailings_by_jacht(records, "Rendezvous")
    elapsed_search = (time.perf_counter() - start) / 20

    # Filter
    start = time.perf_counter()
    for _ in range(20):
        saillog.filter_by_windspeed(records, 10, 20)
    elapsed_filter = (time.perf_counter() - start) / 20

    # Sort
    start = time.perf_counter()
    for _ in range(20):
        saillog.sort_records(records, "timestamp")
    elapsed_sort = (time.perf_counter() - start) / 20

    # Statistics
    start = time.perf_counter()
    for _ in range(20):
        saillog.compute_statistics(records)
    elapsed_stats = (time.perf_counter() - start) / 20

    print(f"Search:       {elapsed_search * 1e6:.2f} us")
    print(f"Filter:       {elapsed_filter * 1e6:.2f} us")
    print(f"Sort:         {elapsed_sort * 1e6:.2f} us")
    print(f"Statistics:   {elapsed_stats * 1e6:.2f} us")


if __name__ == "__main__":
    benchmark_saillog()
