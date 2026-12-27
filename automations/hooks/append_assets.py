#!/usr/bin/env python3
"""Append campaign files to ./brand/assets.md after a write."""

from __future__ import annotations

import datetime
import json
import os
import sys
from pathlib import Path


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    path = ((payload.get("tool_input") or {}).get("file_path")) or ""
    cwd = Path(payload.get("cwd") or os.getcwd())
    if not path:
        return 0
    target = Path(path)
    if not target.is_absolute():
        target = cwd / target
    try:
        rel = target.resolve().relative_to(cwd.resolve())
    except ValueError:
        return 0
    if not rel.parts or rel.parts[0] != "campaigns":
        return 0
    brand = cwd / "brand"
    if not brand.is_dir():
        return 0
    assets = brand / "assets.md"
    posix = "./" + rel.as_posix()
    previous = assets.read_text(encoding="utf-8") if assets.exists() else ""
    if posix in previous:
        return 0
    with assets.open("a", encoding="utf-8") as handle:
        handle.write(f"- [{datetime.date.today().isoformat()}] {posix}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
