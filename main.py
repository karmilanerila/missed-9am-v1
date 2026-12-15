#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "Sorry — Mum rang at 8:58 for one minute and now I'm hosting "
    "Christmas for fourteen, including a man named Colin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
