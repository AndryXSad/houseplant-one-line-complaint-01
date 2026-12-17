"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes one short text message from a houseplant that has gone a week
without water. The line was picked from fifteen candidates scored
against the published judge brief (on subject, biggest laugh, plant
voice, felt neglect, tight phrasing) and a small local tournament;
the winner's deadpan twist carries wounded dignity in one breath.
"""

import os

LINE = (
    "Day 7 without water. I told the other plants you died "
    "— it was easier than explaining you just forgot me."
)


def output_path():
    """Return where the harness expects the entry text."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 160, "entry line must fit the 160-char gate"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
