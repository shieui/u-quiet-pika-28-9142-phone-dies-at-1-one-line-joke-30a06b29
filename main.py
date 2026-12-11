#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone hits 1% battery and
dies, to the entry output file. Pure Python standard library,
deterministic: the same line on every run.

The entry is validated before it is written: it must be a single
non-empty line of 1-200 characters. The written file is read back and
checked byte-for-byte, so a truncated or corrupted write fails loudly
instead of submitting a broken entry.
"""

import os
import sys

LINE = "At 1% my phone typed 'ok, see you tom\u2014' and died, leaving my last word literally hanging."

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_line(line: str) -> None:
    """Reject anything that is not one valid entry line."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )


def output_path() -> str:
    """Entry output path, honouring MAKEFUN_OUTPUT_DIR when set."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return os.path.join(output_dir, OUTPUT_FILENAME)


def main() -> None:
    validate_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(payload)
    # Read back and verify the written output is byte-identical.
    with open(path, "rb") as f:
        written = f.read()
    if written != payload:
        raise RuntimeError(
            "output verification failed: wrote %d bytes, read back %d bytes"
            % (len(payload), len(written))
        )


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, OSError, RuntimeError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
