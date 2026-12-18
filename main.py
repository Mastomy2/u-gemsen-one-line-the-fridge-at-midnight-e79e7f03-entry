#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes the one-sentence entry to /output/entry.txt. The joke stays on
the exact midnight fridge-opening scene: a concrete, true inventory
(seven sauces, half a lemon, nothing to put them on) turns into the
absurd payoff of a band made entirely of drummers.
"""

import os

LINE = (
    "Opening the fridge at midnight, I find seven sauces, half a lemon, "
    "and nothing to put them on, like a band made entirely of drummers."
)


def validate(line: str) -> str:
    """Return the line unchanged once it fits the one-sentence gate."""
    assert 1 <= len(line) <= 280, len(line)
    assert line.strip(), "entry must not be only whitespace"
    return line


def main() -> None:
    line = validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
