"""Tags for one calendar table cell."""

import re


def tags_in(text):
    """Tags for one table cell: midterm-N, midterm-N-review, no-class."""
    text = " ".join(text.split()).lower()
    tags = {f"midterm-{n}-review" for n in re.findall(r"midterm (\d) review", text)}
    tags |= {f"midterm-{n}" for n in re.findall(r"midterm (\d)(?! review)", text)}
    if "no class" in text or "thanksgiving" in text:
        tags.add("no-class")
    return tags
