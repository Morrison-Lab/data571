"""Read the dated tags from the Canvas events file."""

import datetime as dt
import re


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
