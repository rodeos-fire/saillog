# === Stage 85: Версия и список изменений ===
# Project: SailLog
CHANGELOG = [
    {
        "version": "0.1.0",
        "date": "2024-01-15",
        "changes": [
            "Introduced SailLog project structure.",
            "Added SailingTrip entity with boat, route, wind, and date fields.",
            "Added Leg entity representing a single sailing leg.",
        ],
    },
    {
        "version": "0.2.0",
        "date": "2024-02-01",
        "changes": [
            "Added crew member support to SailingTrip.",
            "Added wind direction and speed fields to SailingTrip.",
            "Added leg start and end coordinates.",
        ],
    },
    {
        "version": "0.3.0",
        "date": "2024-02-20",
        "changes": [
            "Added VERSION constant to the project module.",
            "Introduced structured changelog data.",
            "Added function to print the project changelog.",
        ],
    },
]

VERSION = "0.3.0"


def print_changelog() -> None:
    """Print the SailLog project changelog."""
    for entry in CHANGELOG:
        print(f"Version {entry['version']} ({entry['date']}):")
        for change in entry["changes"]:
            print(f"  - {change}")
        print()


if __name__ == "__main__":
    print(f"SailLog {VERSION}")
    print_changelog()
