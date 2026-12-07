#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line — a single line of dialogue in the voice of a
GPS unit speaking to a driver who is completely lost — to /output/entry.txt.
Pure standard library, Python 3.
"""

import os

# The joke's angle: the GPS never admits it is lost. Instead it reframes the
# situation with total confidence — the unmarked dirt track was never a
# wrong turn, it was always the scenic route, and the GPS takes personal
# pride in the "discovery". The humour is the calm, proud voice denying
# the obvious (you are lost) while claiming credit for it.
JOKE_LINE = (
    "You are not lost \u2014 this unmarked dirt track is now your scenic "
    "route, and I am very proud of it."
)

MAX_CHARS = 200


def prepare_line(raw: str) -> str:
    """Normalise a candidate joke line so it can never be written dirty.

    Collapses any runs of whitespace (tabs, double spaces, stray newlines)
    to single spaces and strips leading/trailing whitespace, so the result
    is always exactly one clean line.
    """
    return " ".join(raw.split())


def main() -> None:
    line = prepare_line(JOKE_LINE)
    # Gate: exactly one line, 1-200 characters, valid UTF-8.
    assert 1 <= len(line) <= MAX_CHARS, "joke must be 1-200 characters"
    assert "\n" not in line and "\r" not in line, "joke must be a single line"
    assert line == line.strip(), "joke must not carry surrounding whitespace"
    line.encode("utf-8")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
