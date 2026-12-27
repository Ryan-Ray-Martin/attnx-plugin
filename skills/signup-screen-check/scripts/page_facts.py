#!/usr/bin/env python3
"""Extract title, headings, and CTA-like text from a SaaS landing page."""

from __future__ import annotations

import argparse
import json
import re
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


class Facts(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self.headings: list[str] = []
        self._capture: str | None = None
        self.ctas: list[str] = []
        self._button = False
        self._buf = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {k: (v or "") for k, v in attrs}
        if tag == "title":
            self._in_title = True
        if tag in {"h1", "h2"}:
            self._capture = tag
            self._buf = ""
        if tag in {"a", "button"}:
            label = data.get("aria-label") or ""
            self._button = True
            self._buf = label

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag == self._capture:
            text = self._buf.strip()
            if text:
                self.headings.append(text)
            self._capture = None
        if tag in {"a", "button"} and self._button:
            text = self._buf.strip()
            if text and re.search(r"trial|demo|sign|start|get started|pricing", text, re.I):
                self.ctas.append(text)
            self._button = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()
        if self._capture or self._button:
            self._buf += data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url")
    parser.add_argument("--html")
    args = parser.parse_args()
    if args.html:
        html = Path(args.html).read_text(encoding="utf-8")
    elif args.url:
        with urllib.request.urlopen(args.url, timeout=15) as response:
            html = response.read().decode("utf-8", errors="replace")
    else:
        raise SystemExit("pass --url or --html")
    facts = Facts()
    facts.feed(html)
    print(
        json.dumps(
            {
                "title": facts.title,
                "headings": facts.headings[:6],
                "ctas": facts.ctas[:8],
                "has_proof": bool(re.search(r"customer|used by|trusted|case study|review", html, re.I)),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
