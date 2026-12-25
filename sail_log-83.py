# === Stage 83: Демонстрационный сценарий ===
# Project: SailLog
from datetime import date


def demo():
    from saillog import SailLog

    log = SailLog()

    yacht = "Dufour 42"
    route = "Baltic: Stockholm -> Helsinki"
    wind = "NE 4 (Beaufort)"
    start = date(2024, 6, 15)

    sail = log.create_sail(yacht, route, wind, start)

    log.log_beating(sail, "Upwind", start, date(2024, 6, 15, 18))
    log.log_beating(sail, "Reaching", date(2024, 6, 15, 18), date(2024, 6, 16, 6))
    log.log_beating(sail, "Downwind", date(24, 6, 16, 6), date(2024, 6, 16, 14))

    crew = log.add_crew_member("Anna")
    log.assign_crew(sail, crew)

    for s in log.list_sails():
        print(f"sail_id={s['id']} yacht={s['yacht']}")
        for beat in s["beatings"]:
            print(f"  {beat['name']} {beat['start']} -> {beat['end']}")
        print(f"  crew: {[c['name'] for c in s['crew']]}")
