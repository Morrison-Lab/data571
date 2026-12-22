"""Read the dated tags from the calendar page's grid table."""

import datetime as dt
import re

from canvas_calendar.tags_in import tags_in

FIRST = dt.date(2026, 10, 28)
MONTHS = {m: i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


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
