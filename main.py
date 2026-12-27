#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry.

Writes one line (<=180 chars) to /output/entry.txt: a scathing
restaurant review in the voice of the kitchen smoke alarm.
"""
import os

# First draft (see CANDIDATES.md for the 25-candidate field and
# the head-to-head gate that replaced this line):
# "BEEP - one star: he cremated the garlic bread, blackened the
#  chicken, then fanned me with a tea towel like I was the problem."
# Second editing pass: "blackened" -> "charred" (crisper verb),
# added "stood on a chair" (the universally recognised image of
# someone silencing a detector), kept the blame-twist ending.
LINE = (
    "BEEP — one star: he cremated the garlic bread, charred the "
    "chicken, then stood on a chair fanning me with a tea towel "
    "like I was the problem."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
