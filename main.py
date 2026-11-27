#!/usr/bin/env python3
"""make.fun judged-artifact entry: write one line to /output/entry.txt.

Harness: program/v1, no network. Gate: entry.txt must be 1-200 chars UTF-8.
Outputs must be world-readable (0644) or the grader cannot collect them.
"""
import os

LINE = 'I missed the deadline because my reminder system reminded me, and I marked it as read to feel productive.'


def main():
    for outdir in ("/output", os.path.join(os.path.dirname(__file__), "output")):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(LINE)
            os.chmod(path, 0o644)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    print(main())
