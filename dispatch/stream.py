"""Import newline-delimited events, one durable transaction per delivery."""

import argparse
import json
import sys
from contextlib import closing

from .events import Event
from .inbox import Inbox, ReplayConflict
from .render import card


def ingest(inbox, source, errors):
    inserted = replayed = rejected = conflicts = 0
    for number, line in enumerate(source, start=1):
        if not line.strip():
            continue
        try:
            event = Event.parse(line)
            card(event)  # Validate that the stored event can be rendered.
            if inbox.accept(event):
                inserted += 1
            else:
                replayed += 1
        except ReplayConflict as exc:
            print(f"line {number}: {exc}", file=errors)
            rejected += 1
            conflicts += 1
        except ValueError as exc:
            print(f"line {number}: {exc}", file=errors)
            rejected += 1
    return {"inserted": inserted, "replayed": replayed, "rejected": rejected, "conflicts": conflicts}


def main() -> int:
    parser = argparse.ArgumentParser(description="Carrier webhook inbox")
    parser.add_argument("command", choices=["ingest", "feed"])
    parser.add_argument("--db", default="parcel.sqlite3")
    args = parser.parse_args()
    with closing(Inbox(args.db)) as inbox:
        if args.command == "ingest":
            counts = ingest(inbox, sys.stdin, sys.stderr)
            print(json.dumps(counts))
            return int(counts["rejected"] > 0)
        for event in inbox.events():
            print(json.dumps(card(event)))
    return 0
