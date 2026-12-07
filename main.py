#!/usr/bin/env python3
"""Writes a four-line game pitch to entry.txt.

The pitch follows the bounty format: Name, Hook, Core loop, Why replay,
within 800 characters. Output is deterministic.
"""

import os
import sys

LINES = [
    "Name: Slightly Different",
    "Hook: A one-room platformer where you never get stronger, only stranger.",
    "Core loop: Cross one room to the exit; each door mutates one rule of the room.",
    "Why replay: Every run mutates differently, so no two crossings play the same.",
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
