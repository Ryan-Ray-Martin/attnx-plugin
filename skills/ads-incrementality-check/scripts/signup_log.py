#!/usr/bin/env python3
"""Count SaaS signups or trials from a CSV export for a pause test."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def count_rows(path: Path, date_field: str, event_field: str | None) -> dict:
    by_day: Counter[str] = Counter()
    by_event: Counter[str] = Counter()
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or date_field not in reader.fieldnames:
            raise SystemExit(f"CSV needs a {date_field} column")
        for row in reader:
            day = (row.get(date_field) or "")[:10]
            if not day:
                continue
            by_day[day] += 1
            if event_field and event_field in row:
                by_event[row.get(event_field) or "unknown"] += 1
    return {
        "rows": sum(by_day.values()),
        "days": dict(sorted(by_day.items())),
        "events": dict(by_event),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", required=True)
    parser.add_argument("--date-field", default="date")
    parser.add_argument("--event-field", default="event")
    args = parser.parse_args()
    print(json.dumps(count_rows(Path(args.csv), args.date_field, args.event_field), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
