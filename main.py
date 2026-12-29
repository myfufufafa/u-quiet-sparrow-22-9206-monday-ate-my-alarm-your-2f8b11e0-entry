"""Deterministic entry writer.

Writes the fixed ENTRY text to entry.txt with a single trailing
newline, UTF-8 encoding, and LF line endings. The output is
byte-identical on every run: no randomness, timestamps, or
environment-dependent content is included.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 Monday ate my alarm, swallowed my keys, "
    "and left my patience on read; I'm inbound, lightly chewed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
