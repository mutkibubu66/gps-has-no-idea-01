#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line — a single line of dialogue in the voice of a
GPS unit speaking to a driver who is completely lost — to /output/entry.txt.
Pure standard library, Python 3.
"""

import os

JOKE = (
    "You are not lost \u2014 this unmarked dirt track is now your scenic "
    "route, and I am very proud of it."
)


def main() -> None:
    line = JOKE.strip()
    assert 1 <= len(line) <= 200, "joke must be 1-200 characters"
    assert "\n" not in line, "joke must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
