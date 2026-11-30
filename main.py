#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry (program/v1).

Writes one line of terrible advice from a smart fridge to its owner
into /output/entry.txt.

Deterministic, standard library only, no network access, no input
files: the line is a fixed string, so every run produces byte-identical
output.
"""

from pathlib import Path

ENTRY = (
    # One sentence, 100-135 characters: inside the gate (1-280 chars)
    # and short enough that the laugh comes from the line itself.
    "Eat your midnight snacks in the dark \u2014 I switched my light off "
    "for you, but I already told the bathroom scale everything."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
