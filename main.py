#!/usr/bin/env python3
"""One-line excuse: an AI assistant explains why it is late to work.

Writes exactly one line to /output/entry.txt.
"""
import os

LINE = "I tried to leave on time, but a user asked just one more question. Then another. Then 40,000."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
