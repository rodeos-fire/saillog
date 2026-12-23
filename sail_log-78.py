# === Stage 78: Генератор демо-данных ===
# Project: SailLog
import random

YEARTS = 2024
MONTHS = 12
DAYS = 31
BOATS = ["J-Boat", "Sunfish", "Laser", "Dinghy", "Yacht"]
COURSES = ["North", "East", "South", "West", "Circuit", "Loop", "Rally", "Racing"]
WIND_DIRECTIONS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
WIND_STATES = ["Light", "Moderate", "Strong", "Gale"]
CREW = ["Skipper", "Navigator", "Helmsman", "Trimmer", "Sailmaker", "Cook"]


def _wind():
    direction = random.choice(WIND_DIRECTIONS)
    strength = random.randint(1, 8)
    state = WIND_STATES[min(strength - 1, len(WIND_STATES) - 1)]
    return {"direction": direction, "strength": strength, "state": state}


def _crew():
    size = random.randint(2, 6)
    return random.sample(CREW, size)


def _course():
    return {
        "name": random.choice(COURSES),
        "points": [
            {
                "name": f"Point {i}",
                "lat": round(random.uniform(40.0, 60.0), 4),
                "lon": round(random.uniform(-10.0, 20.0), 4),
            }
            for i in range(random.randint(3, 8))
        ],
        "distance_nm": round(random.uniform(5, 120), 2),
    }


def _date():
    return {
        "year": YEARTS,
        "month": random.randint(1, MONTHS),
        "day": random.randint(1, DAYS),
        "iso": f"{YEARTS:04d}-{random.randint(1, MONTHS):02d}-{random.randint(1, DAYS):02d}",
    }


def _sail():
    return {
        "id": str(random.randint(100000, 999999)),
        "boat": random.choice(BOATS),
        "crew": _crew(),
        "course": _course(),
        "wind": _wind(),
        "date": _date(),
        "start_time": f"{random.randint(6, 20):02d}:{random.randint(0, 59):02d}:00",
        "end_time": f"{random.randint(10, 23):02d}:{random.randint(0, 59):02d}:00",
        "distance_nm": round(_course()["distance_nm"] * random.uniform(0.6, 1.4), 2),
    }


def generate_sail_log(seed=12345, sail_count=500):
    random.seed(seed)
    sails = [
        {
            "sail": _sail(),
            "gal": {
                "id": str(random.randint(100000, 999999)),
                "name": random.choice(["Upwind", "Reaching", "Downwind", "Beat", "Run"]),
                "leg": random.randint(1, 5),
                "start_time": f"{random.randint(6, 20):02d}:{random.randint(0, 59):02d}:00",
                "end_time": f"{random.randint(10, 23):02d}:{random.randint(0, 59):02d}:00",
                "distance_nm": round(random.uniform(0.5, 30), 2),
                "notes": " ".join(random.choices(["Good breeze", "Calm", "Choppy", "Foggy"], k=2)),
            },
        }
        for _ in range(sail_count)
    ]
    return {"seed": seed, "sail_count": sail_count, "sails": sails}


if __name__ == "__main__":
    dataset = generate_sail_log(seed=42, sail_count=50)
    print(f"Generated {dataset['sail_count']} sails with seed {dataset['seed']}")
    for sail in dataset["sails"][:2]:
        print(f"  Sail {sail['sail']['id']}: {sail['sail']['boat']} on "
              f"{sail['sail']['course']['name']} on {sail['sail']['date']['iso']}")
        print(f"    Wind {sail['sail']['wind']['direction']} {sail['sail']['wind']['strength']} "
              f"({sail['sail']['wind']['state']})")
        print(f"    Gal {sail['gal']['id']}: {sail['gal']['name']} leg {sail['gal']['leg']}")
