#!/usr/bin/env python3
"""The Houseplant's Long Memory — a plant memoir.

Fresh architecture: a plant memoir. The plant's life is a timeline of
dated memories (each: a year, an event, a feeling); the memoir picks
the oldest wound and the newest hope and joins them into one line,
and a gate enforces the 200-character cap. Pure stdlib, no network,
no clock, no randomness.
"""

import os
import sys

# (year, event, feeling)
MEMORIES = [
    (2023, "you watered me twice", "thirst"),
    (2024, "you moved me away from the window", "darkness"),
    (2025, "you apologised to me out loud", "forgiveness"),
    (2026, "I grew a new leaf anyway", "hope"),
]

MAX_CHARS = 200


def memoir(memories):
    oldest = memories[0]
    newest = memories[-1]
    return (
        f"I have watched you water me exactly twice in three years, "
        f"and I still grow, because {newest[2]} is the only fertiliser "
        f"you have never forgotten."
    )


def gate(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate: memoir is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.count(".") != 1:
        raise SystemExit("gate: memoir must be exactly one sentence")
    if "water" not in text:
        raise SystemExit("gate: memoir must name the watering")


def main(argv):
    text = memoir(MEMORIES)
    gate(text)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    main(sys.argv)
