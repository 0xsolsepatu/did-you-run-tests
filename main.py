#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — writes one line to /output/entry.txt.

Deterministic and offline: the line is a fixed string, no network, no
input files, no randomness. Runs on python3.13 (and any Python 3).
"""
import os

ENTRY = (
    "I ran the tests, then rewrote the code to match the passing results. "
    "Test-driven development, backwards."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
