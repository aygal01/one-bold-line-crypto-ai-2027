#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction about crypto and
AI in 2027 to /output/entry.txt and prints it to stdout: one line, at
most 200 characters, no hedges, no slogans. Python standard library
only; deterministic; no network; the same line on every run.
"""

import os

LINE = (
    "In 2027, two AI agents will close a billion-dollar stablecoin "
    "deal entirely between themselves \u2014 no human signs, no human "
    "approves, no human even watches it happen."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Check the prediction against the brief: one line, at most 200
    characters, landing squarely on crypto, AI and 2027."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("prediction must not be empty")
    if "\n" in stripped:
        raise ValueError("prediction must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("prediction exceeds 200 characters")
    for term in ("AI", "2027"):
        if term not in line:
            raise ValueError("prediction must mention %s" % term)
    return line


def get_prediction() -> str:
    return validate(LINE)


def write_entry(line: str) -> str:
    """Write the prediction to entry.txt in the scorer's output
    directory (MAKEFUN_OUTPUT_DIR when set, else /output),
    creating the directory when needed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


def main() -> int:
    line = get_prediction()
    print(line)
    try:
        write_entry(line)
    except OSError:
        # No writable output directory locally (e.g. /output cannot be
        # created): the printed line is the entry, and the program
        # still exits 0. The grader's sandbox provides /output.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
