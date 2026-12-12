# === Stage 59: Подкоманды argparse ===
# Project: SailLog
import argparse
import json
import os
import sys

SAILLOG_DIR = "saillog_data"
SAILLOG_FILE = os.path.join(SAILLOG_DIR, "sailings.json")

SAILING_ID = "sailing"
YACHT = "yacht"
ROUTE = "route"
WIND = "wind"
DATE = "date"
SAILINGS = "sailings"

def load_sailings():
    if not os.path.exists(SAILLOG_FILE):
        return []
    try:
        with open(SAILLOG_FILE, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, list):
            return data
        if isinstance(data, dict) and SAILINGS in data:
            return data[SAILINGS]
        return []
    except (json.JSONDecodeError, OSError):
        return []

def save_sailings(sailings):
    os.makedirs(SAILLOG_DIR, exist_ok=True)
    with open(SAILLOG_FILE, "w", encoding="utf-8") as fh:
        json.dump(sailings, fh, ensure_ascii=False, indent=2)

def build_parser():
    parser = argparse.ArgumentParser(prog="saillog", description="SailLog: sailing log")
    sub = parser.add_subparsers(dest="command")
    add_p = sub.add_parser("add", help="add a sailing")
    add_p.add_argument("--yacht", required=True)
    add_p.add_argument("--route", required=True)
    add_p.add_argument("--wind", required=True)
    add_p.add_argument("--date", required=True)
    list_p = sub.add_parser("list", help="list sailings")
    show_p = sub.add_parser("show", help="show one sailing")
    show_p.add_argument("id", help="sailing id")
    return parser

def cmd_add(args):
    sailings = load_sailings()
    entry = {
        SAILING_ID: args.id,
        YACHT: args.yacht,
        ROUTE: args.route,
        WIND: args.wind,
        DATE: args.date,
    }
    sailings.append(entry)
    save_sailings(sailings)

def cmd_list(args):
    sailings = load_sailings()
    for entry in sailings:
        print(entry.get(SAILING_ID))

def cmd_show(args):
    sailings = load_sailings()
    for entry in sailings:
        if entry.get(SAILING_ID) == args.id:
            print(json.dumps(entry, ensure_ascii=False, indent=2))
            return
    print(f"sailing {args.id} not found", file=sys.stderr)
    sys.exit(1)

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "add":
        cmd_add(args)
    elif args.command == "list":
        cmd_list(args)
    elif args.command == "show":
        cmd_show(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
