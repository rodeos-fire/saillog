# === Stage 47: Миграции схемы ===
# Project: SailLog
import copy
from datetime import date


class MigrationError(Exception):
    pass


def apply_migration(source, target, migration):
    if migration.from_version is None or migration.to_version is None:
        raise MigrationError("migration must define from_version and to_version")
    if migration.from_version != source:
        raise MigrationError(
            f"expected source version {migration.from_version}, got {source}"
        )
    if migration.to_version != target:
        raise MigrationError(
            f"migration target {migration.to_version} does not match {target}"
        )
    return migration.migrate(source, target)


class Migration:
    def __init__(self, from_version, to_version, migrate):
        self.from_version = from_version
        self.to_version = to_version
        self.migrate = migrate


def build_migrations():
    return [
        Migration(1, 2, _migrate_1_to_2),
        Migration(2, 3, _migrate_2_to_3),
        Migration(3, 4, _migrate_3_to_4),
    ]


def migrate_schema(data, source_version, target_version, migrations):
    if source_version == target_version:
        return copy.deepcopy(data)
    if source_version > target_version:
        raise MigrationError(
            f"downgrade from {source_version} to {target_version} is not supported"
        )
    current = source_version
    payload = copy.deepcopy(data)
    while current < target_version:
        step = next(
            m for m in migrations if m.from_version == current and m.to_version == current + 1
        )
        payload = apply_migration(payload, current + 1, step)
        current += 1
    return payload


def _migrate_1_to_2(sailings):
    migrated = []
    for sailing in sailings:
        leg = sailing["legs"][0]
        wind = leg.get("wind_speed")
        leg["wind_speed_mph"] = wind if wind is not None else 0.0
        del leg["wind_speed"]
        sailing["version"] = 2
        migrated.append(sailing)
    return migrated


def _migrate_2_to_3(sailings):
    migrated = []
    for sailing in sailings:
        sailing["crew_capacity"] = sailing.get("crew_capacity", 6)
        for leg in sailing["legs"]:
            leg["wind_direction"] = leg.get("wind_direction", "NE")
        sailing["version"] = 3
        migrated.append(sailing)
    return migrated


def _migrate_3_to_4(sailings):
    migrated = []
    for sailing in sailings:
        departure = sailing["departure_date"]
        if isinstance(departure, str):
            year, month, day = map(int, departure.split("-"))
            sailing["departure_date"] = date(year, month, day)
        sailing["version"] = 4
        migrated.append(sailing)
    return migrated
