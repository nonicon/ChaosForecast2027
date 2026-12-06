#!/usr/bin/env python3
"""Chaos Forecast 2027 — entry program for The 2027 Chaos Forecast Open.

Writes a single forecast line of at most 140 characters to
``<output>/entry.txt``, where ``<output>`` is the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` in the grader).

The line is a fixed, hand-written forecast: a single photographable street-level
scene (a bread line stretching past closed storefronts), one concrete price
($8 bread) and one concrete jobs figure (a 15% unemployment notice), making
the forecast of how chaotic the 2027 economic crisis will be specific,
memorable and grounded in prices and jobs.

Standard library only; no network, no secrets, no input files.
"""

import os
import sys

# The forecast line: 127 characters, one line, plain UTF-8 text.
FORECAST = (
    "In 2027, $8 bread lines wrap three blocks past shuttered storefronts, "
    "and the unemployment notice taped to the glass reads 15%."
)

MAX_LENGTH = 140


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    line = FORECAST.strip()
    if not line:
        print("error: forecast line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: forecast must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_LENGTH:
        print(
            "error: forecast is %d characters, over the %d limit"
            % (len(line), MAX_LENGTH),
            file=sys.stderr,
        )
        return 1

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
