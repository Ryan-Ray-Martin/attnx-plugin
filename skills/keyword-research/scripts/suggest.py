#!/usr/bin/env python3
"""Group seed topics for a SaaS keyword plan. Network fetch is optional."""

from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request

JOBS = ("problem", "alternative", "integration", "pricing", "how-to")


def suggestions(seed: str, offline: bool) -> list[str]:
    if offline:
        return [
            f"{seed} for startups",
            f"{seed} vs spreadsheet",
            f"{seed} integration",
            f"{seed} pricing",
            f"how to set up {seed}",
        ]
    query = urllib.parse.urlencode({"q": seed, "client": "firefox"})
    url = f"https://suggestqueries.google.com/complete/search?{query}"
    with urllib.request.urlopen(url, timeout=10) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return [item for item in payload[1] if isinstance(item, str)]


def plan(seed: str, items: list[str]) -> dict:
    grouped = {job: [] for job in JOBS}
    for item in items:
        lower = item.lower()
        if " vs " in lower or "alternative" in lower:
            grouped["alternative"].append(item)
        elif "integrat" in lower or "api" in lower:
            grouped["integration"].append(item)
        elif "pric" in lower or "cost" in lower:
            grouped["pricing"].append(item)
        elif lower.startswith("how ") or "setup" in lower or "set up" in lower:
            grouped["how-to"].append(item)
        else:
            grouped["problem"].append(item)
    return {"seed": seed, "topics": grouped}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", required=True)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    try:
        items = suggestions(args.seed, args.offline)
    except Exception:
        items = suggestions(args.seed, offline=True)
    print(json.dumps(plan(args.seed, items), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
