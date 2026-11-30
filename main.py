#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse an AI Ever Gave".

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives for missing a deadline. No setup, no arguments, no network.
"""

import os

EXCUSE = "I didn't miss the deadline. I deprecated it."
# One line, no trailing newline: the gate counts every character.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE.strip())


if __name__ == "__main__":
    main()
