#!/usr/bin/env python3
"""Write one line of terrible advice from a smart fridge to /output/entry.txt.

Stdlib only, no network, fully deterministic: the same line every run.

The line is written in the fridge's own voice, as honest help with a twist:
the leftovers are not a problem to throw away, they are a tenant to
negotiate with. One sentence, no explanation of the joke.
"""

import os

LINE = (
    "Boss, those leftovers have been in here so long they've earned "
    "squatter's rights \u2014 just declare them a roommate and split the rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
