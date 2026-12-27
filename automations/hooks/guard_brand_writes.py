#!/usr/bin/env python3
"""Keep agent writes inside ./brand and ./campaigns when those folders exist."""

from __future__ import annotations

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
    brand = cwd / "brand"
    campaigns = cwd / "campaigns"
    if not brand.is_dir() and not campaigns.is_dir():
        return 0
    top = rel.parts[0] if rel.parts else ""
    if top in {"brand", "campaigns"}:
        return 0
    print(
        "keep writes inside ./brand and ./campaigns; do not write company files elsewhere",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
