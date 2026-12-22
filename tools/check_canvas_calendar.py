#!/usr/bin/env python3
"""Fail when tools/canvas-calendar-events.json and chapters/calendar.qmd disagree.

The Canvas events file feeds teaching-tools canvas/sync_calendar.py. The calendar page
is the table students read. This compares the dates of the midterms, the midterm
reviews and the no-class days in the two, from 2026-10-28 on (the events file leaves
earlier dates out). Class meetings and office hours are not in the table's cells.

Usage: python3 tools/check_canvas_calendar.py [events.json] [calendar.qmd]
"""

import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIRST = dt.date(2026, 10, 28)
MONTHS = {m: i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def tags_in(text):
    """Tags for one table cell: midterm-N, midterm-N-review, no-class."""
    text = " ".join(text.split()).lower()
    tags = {f"midterm-{n}-review" for n in re.findall(r"midterm (\d) review", text)}
    tags |= {f"midterm-{n}" for n in re.findall(r"midterm (\d)(?! review)", text)}
    if "no class" in text or "thanksgiving" in text:
        tags.add("no-class")
    return tags


def table_tags(qmd):
    """Map date -> tags from the calendar's grid table."""
    found = {}
    block = []
    for line in qmd.splitlines() + ["+---"]:
        if line.startswith("+"):
            rows = [[c.strip() for c in b.strip().strip("|").split("|")] for b in block]
            block = []
            if not rows or not rows[0][0].startswith("**Week"):
                continue
            first = "\n".join(r[0] for r in rows)
            m = re.search(r"([A-Z][a-z]{2}) (\d+) -- ([A-Z][a-z]{2}) (\d+)", first)
            if not m:
                continue
            sunday = dt.date(2026, MONTHS[m.group(1)], int(m.group(2)))
            for col in range(1, 6):
                cell = " ".join(r[col] for r in rows if len(r) > col)
                day = sunday + dt.timedelta(days=col)
                if day >= FIRST and tags_in(cell):
                    found.setdefault(day, set()).update(tags_in(cell))
        elif line.startswith("|"):
            block.append(line)
    return found


def events_tags(config):
    """Map date -> tags from the events file."""
    found = {}
    for event in config["events"]:
        key = event["key"]
        tag = "no-class" if key.startswith("no-class") else key
        if not (re.fullmatch(r"midterm-\d(-review)?", key) or tag == "no-class"):
            continue
        dates = []
        if "repeat" in event:
            day = dt.date.fromisoformat(event["repeat"]["from"])
            last = dt.date.fromisoformat(event["repeat"]["to"])
            days = {["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"].index(d)
                    for d in event["repeat"]["weekdays"]}
            while day <= last:
                if day.weekday() in days:
                    dates.append(day)
                day += dt.timedelta(days=1)
        else:
            dates.append(dt.date.fromisoformat(event["date"]))
        for d in dates:
            found.setdefault(d, set()).add(tag)
    return found


def main(argv):
    events = Path(argv[1]) if len(argv) > 1 else ROOT / "tools/canvas-calendar-events.json"
    qmd = Path(argv[2]) if len(argv) > 2 else ROOT / "chapters/calendar.qmd"
    table = table_tags(qmd.read_text())
    listed = events_tags(json.loads(events.read_text()))
    if not table:
        sys.exit("No midterm, review or no-class cells found in the calendar table; the parser is broken.")
    problems = []
    for day in sorted(set(table) | set(listed)):
        if table.get(day, set()) != listed.get(day, set()):
            problems.append(f"{day:%a %b %d}: calendar table {sorted(table.get(day, []))}, "
                            f"events file {sorted(listed.get(day, []))}")
    if problems:
        sys.exit("The calendar table and the Canvas events file disagree:\n  " + "\n  ".join(problems))
    print(f"{sum(map(len, table.values()))} dated entries agree.")


if __name__ == "__main__":
    main(sys.argv)
