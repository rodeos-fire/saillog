# === Stage 60: Режим dry-run ===
# Project: SailLog
import argparse
import json
import os
import sys


def _load_registry(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    return []


def _save_registry(path, registry):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(registry, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def _find_sail_out(registry, yachtsman, route, date):
    for index, sail_out in enumerate(registry):
        if (
            sail_out.get("yachtsman") == yachtsman
            and sail_out.get("route") == route
            and sail_out.get("date") == date
        ):
            return index
    return None


def _add_sail_out(registry, yachtsman, route, date, wind):
    index = _find_sail_out(registry, yachtsman, route, date)
    if index is None:
        registry.append(
            {
                "yachtsman": yachtsman,
                "route": route,
                "date": date,
                "wind": wind,
            }
        )
        return len(registry) - 1
    registry[index]["wind"] = wind
    return index


def _remove_sail_out(registry, yachtsman, route, date):
    index = _find_sail_out(registry, yachtsman, route, date)
    if index is None:
        return None
    removed = registry.pop(index)
    return removed


def _print_sail_out_changes(sail_out):
    print("Sail out would be modified:")
    print(f"  yachtsman : {sail_out['yachtsman']}")
    print(f"  route     : {sail_out['route']}")
    print(f"  date      : {sail_out['date']}")
    print(f"  wind      : {sail_out['wind']} -> {sail_out['wind']}")


def _print_added_sail_out(sail_out):
    print("Sail out would be added:")
    print(f"  yachtsman : {sail_out['yachtsman']}")
    print(f"  route     : {sail_out['route']}")
    print(f"  date      : {sail_out['date']}")
    print(f"  wind      : {sail_out['wind']}")


def _print_removed_sail_out(sail_out):
    print("Sail out would be removed:")
    print(f"  yachtsman : {sail_out['yachtsman']}")
    print(f"  route     : {sail_out['route']}")
    print(f"  date      : {sail_out['date']}")
    print(f"  wind      : {sail_out['wind']}")


def _handle_add(args, registry):
    if args.dry_run:
        _print_added_sail_out({"yachtsman": args.yachtsman, "route": args.route, "date": args.date, "wind": args.wind})
        return
    index = _add_sail_out(registry, args.yachtsman, args.route, args.date, args.wind)
    _save_registry(args.registry_path, registry)
    print(f"Saved sail out at index {index}.")


def _handle_remove(args, registry):
    if args.dry_run:
        removed = _remove_sail_out(registry, args.yachtsman, args.route, args.date)
        if removed is None:
            print("No matching sail out to remove.")
            return
        _print_removed_sail_out(removed)
        return
    removed = _remove_sail_out(registry, args.yachtsman, args.route, args.date)
    if removed is None:
        print("No matching sail out to remove.")
        return
    _save_registry(args.registry_path, registry)
    print(f"Removed sail out for {removed['yachtsman']} on {removed['date']}.")


def build_parser():
    parser = argparse.ArgumentParser(description="SailLog sail out manager.")
    parser.add_argument("--registry", default="saillog.json", help="Registry file path.")
    parser.add_argument("--dry-run", action="store_true", help="Do not modify the registry.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new sail out.")
    add_parser.add_argument("--yachtsman", required=True, help="Yachtsman name.")
    add_parser.add_argument("--route", required=True, help="Sailing route.")
    add_parser.add_argument("--date", required=True, help="Sailing date.")
    add_parser.add_argument("--wind", required=True, help="Wind condition.")
    add_parser.set_defaults(func=_handle_add)

    remove_parser = subparsers.add_parser("remove", help="Remove a sail out.")
    remove_parser.add_argument("--yachtsman", required=True, help="Yachtsman name.")
    remove_parser.add_argument("--route", required=True, help="Sailing route.")
    remove_parser.add_argument("--date", required=True, help="Sailing date.")
    remove_parser.set_defaults(func=_handle_remove)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    registry = _load_registry(args.registry)
    args.func(args, registry)


if __name__ == "__main__":
    main()
