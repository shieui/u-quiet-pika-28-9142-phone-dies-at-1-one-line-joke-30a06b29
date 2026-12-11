#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone hits 1% battery and
dies, to /output/entry.txt. Pure Python standard library, deterministic:
the same line on every run.
"""

import os

LINE = "At 1% my phone typed 'ok, see you tom\u2014' and died, leaving my last word literally hanging."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
