#!/usr/bin/env python3
"""Writes a four-line game pitch to entry.txt.

The pitch follows the bounty format: Name, Hook, Core loop, Why replay,
within 800 characters. Output is deterministic.
"""

import os
import sys

LINES = [
    "Name: Slightly Different",
    "Hook: A one-room platformer where you never get stronger, only stranger: every door you open mutates one rule of the room instead of upgrading you.",
    "Core loop: In the first 30 seconds you cross a single room to the exit; its three doors each bend one rule (gravity tilts, the floor exists only while you move, your shadow steps first) and you improvise a crossing from whatever the room has become.",
    "Why replay: No two rooms mutate the same way twice, and mastery means adapting faster, not grinding bigger numbers: a little more different beats a little better, so run 100 still surprises you.",
]


def validate(lines):
    if len(lines) != 4:
        raise ValueError("pitch must be exactly four lines")
    labels = ["Name:", "Hook:", "Core loop:", "Why replay:"]
    for line, label in zip(lines, labels):
        if not line.startswith(label):
            raise ValueError(f"line must start with {label}")
    text = "\n".join(lines)
    if len(text) > 800:
        raise ValueError("pitch must be within 800 characters")
    if len(text.split()) > 120:
        raise ValueError("pitch must be within 120 words")


def main():
    validate(LINES)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(LINES) + "\n")
    os.chmod(path, 0o644)
    print("\n".join(LINES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
