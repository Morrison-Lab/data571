#!/usr/bin/env python3
"""Fail when tools/canvas-calendar-events.json and chapters/calendar.qmd disagree.

The Canvas events file feeds teaching-tools canvas/sync_calendar.py. The calendar page
is the table students read. This compares the dates of the midterms, the midterm
reviews and the no-class days in the two, from 2026-10-28 on (the events file leaves
earlier dates out). Class meetings and office hours are not in the table's cells.
The two readers live in tools/canvas_calendar/, one function per file.

Usage: python3 tools/check_canvas_calendar.py [events.json] [calendar.qmd]
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from canvas_calendar.events_tags import events_tags  # noqa: E402
from canvas_calendar.table_tags import table_tags  # noqa: E402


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
