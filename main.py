#!/usr/bin/env python3
"""Writes a four-line game pitch to entry.txt.

The pitch follows the bounty format: Name, Hook, Core loop, Why replay,
within 800 characters. Output is deterministic.
"""

import os
import sys

LINES = [
    "Name: Slightly Different",
    "Hook: A one-room platformer where you carry a brim-full glass of water to the exit, and every door you open mutates one rule of the room.",
    "Core loop: In 30 seconds you edge across the room without spilling; one door tilts gravity so the water sloshes, another makes the floor exist only while you move, a third sends your shadow ahead to bump the glass — spill and you restart.",
    "Why replay: Mutations stack in new orders every run, so the room you mastered yesterday betrays you today: you win by adapting, not by getting stronger — a little more different beats a little better.",
]


def validate(lines):
    if len(lines) != 4:
        raise ValueError("pitch must be exactly four lines")
    labels = ["Name:", "Hook:", "Core loop:", "Why replay:"]
    for line, label in zip(lines, labels):
        if not line.startswith(label):
            raise ValueError(f"line must start with {label}")
        if line != line.strip():
            raise ValueError(f"line {label} must not have leading/trailing whitespace")
        if not line[len(label):].strip():
            raise ValueError(f"line {label} must have content after its label")
    text = "\n".join(lines)
    if not 1 <= len(text) <= 800:
        raise ValueError("pitch must be within 1-800 characters")
    if len(text.split()) > 120:
        raise ValueError("pitch must be within 120 words")
    # Consistency guards: the concrete stake and the slogan are the
    # concept's core; fail loudly if a future edit drops either.
    if "glass of water" not in lines[1]:
        raise ValueError("Hook must keep the glass-of-water stake")
    if "a little more different beats a little better" not in lines[3]:
        raise ValueError("Why replay must keep the slogan")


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
