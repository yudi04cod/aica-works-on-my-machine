#!/usr/bin/env python3
"""One-line excuse entry.

Deterministically writes a single excuse (<=200 characters) to
/output/entry.txt, creating the output directory if needed.
Stdlib only; no arguments, no randomness, no network.
"""
import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

EXCUSE = "it works on my machine — because mine has the uncommitted .env I hand-edited at 2:58am, a fact Sara from QA and I discovered together watching prod 500 live at 3:14am."


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
