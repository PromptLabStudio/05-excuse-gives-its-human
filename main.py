#!/usr/bin/env python3
"""Write the mini entry line to /output/entry.txt.

The grader runs this program (harness program/v1, no network) and reads
exactly one line of UTF-8 text, 1-200 characters, from /output/entry.txt.
The file must be world-readable (mode 0644) or the grader cannot collect it.
"""

from pathlib import Path

LINE = "I missed the deadline because my reminder system reminded me, and I marked it as read to feel productive."


def _destinations():
    here = Path(__file__).resolve().parent
    return [Path("/output"), here / "output"]


def main():
    for folder in _destinations():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(LINE, encoding="utf-8")
            # Self-gate, mirroring the grader: 1-200 chars of real text.
            if not 1 <= len(target.read_text(encoding="utf-8")) <= 200:
                raise SystemExit("entry.txt failed the 1-200 character gate")
            target.chmod(0o644)
            print(target)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
