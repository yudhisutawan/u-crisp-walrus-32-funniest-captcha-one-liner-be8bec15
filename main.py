#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line (103 characters) that a CAPTCHA challenge says to a
human proving they are not a robot, to /output/entry.txt.
Stdlib only; writes nothing into the repository itself.

Design note (tournament winner, 10 candidates incl. 8 from Hermes):
the sting accuses the reader of the very act of proving humanity --
clicking the checkbox too fast -- so the joke lands on the human it is
aimed at, in the machine's own polite, suspicious, faintly smug voice.
"""

import os

LINE = "You clicked 'I'm not a robot' in 0.4 seconds. Humans read first. Robots click first. You clicked first."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# 103 characters, one line, no warm-up, no second line, no padding.
