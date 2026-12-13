# SPDX-License-Identifier: MIT
"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home.
"""

import os

LINE = (
    "Klepon: boil the pandan rice balls till they bob up like they heard "
    "gossip, roll them warm in coconut with a pinch of salt, and bite over "
    "the sink \u2014 molten palm sugar waits for no one."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the recipe line to ``path`` and return it.

    The gate accepts 1 to 200 UTF-8 characters, so the line is checked
    before anything touches disk; a bad edit fails loudly here instead
    of silently ranking below every judged entry.
    """
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} characters, gate is 1-200")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return LINE


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
