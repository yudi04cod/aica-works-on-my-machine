#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt (deterministic)."""
import os

LINE = (
    "it works on my machine \u2014 because mine has the uncommitted .env "
    "I hand-edited at 2:58am, a fact Sara from QA and I discovered "
    "together watching prod 500 live at 3:14am."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
