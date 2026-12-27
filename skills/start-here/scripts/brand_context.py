#!/usr/bin/env python3
"""Print a short inventory of ./brand files for an agent."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

FILES = (
    "brand.yaml",
    "voice-profile.md",
    "positioning.md",
    "audience.md",
    "voc.md",
    "competitors.md",
    "keyword-plan.md",
    "learnings.md",
    "assets.md",
)


def inventory(brand_dir: Path) -> dict:
    files = {}
    for name in FILES:
        path = brand_dir / name
        files[name] = {
            "exists": path.is_file(),
            "bytes": path.stat().st_size if path.is_file() else 0,
        }
    return {
        "brand_dir": str(brand_dir),
        "ready": (brand_dir / "brand.yaml").is_file(),
        "files": files,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brand-dir", default="./brand")
    args = parser.parse_args()
    print(json.dumps(inventory(Path(args.brand_dir)), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
