#!/usr/bin/env python3
"""Summarize titles, canonicals, and crawler blocks from a URL or HTML file."""

from __future__ import annotations

import argparse
import json
import re
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self.canonical = ""
        self._in_title = False
        self.headings: list[str] = []
        self._heading: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        if tag == "title":
            self._in_title = True
        if tag == "link" and data.get("rel") == "canonical":
            self.canonical = data.get("href") or ""
        if tag in {"h1", "h2"}:
            self._heading = tag

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag == self._heading:
            self._heading = None

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()
        if self._heading:
            text = data.strip()
            if text:
                self.headings.append(text)


def load(url: str | None, html_path: str | None) -> str:
    if html_path:
        return Path(html_path).read_text(encoding="utf-8")
    if not url:
        raise SystemExit("pass --url or --html")
    with urllib.request.urlopen(url, timeout=15) as response:
        return response.read().decode("utf-8", errors="replace")


def robots_blocks(robots: str) -> list[str]:
    blocked = []
    agent = None
    for raw in robots.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        key, _, value = line.partition(":")
        key = key.strip().lower()
        value = value.strip()
        if key == "user-agent":
            agent = value
        elif key == "disallow" and value == "/" and agent:
            blocked.append(agent)
    return blocked


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url")
    parser.add_argument("--html")
    parser.add_argument("--robots")
    args = parser.parse_args()
    html = load(args.url, args.html)
    page = PageParser()
    page.feed(html)
    robots = Path(args.robots).read_text(encoding="utf-8") if args.robots else ""
    report = {
        "title": page.title,
        "canonical": page.canonical,
        "headings": page.headings[:8],
        "blocked_crawlers": robots_blocks(robots),
        "has_signup_link": bool(re.search(r"sign[\s-]?up|start (a )?trial|get started", html, re.I)),
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
