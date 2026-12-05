#!/usr/bin/env python3
"""Rinse and Rest — The Hundred-Play Pitch Jam entry.

Writes the four-line game pitch to /output/entry.txt (or to the directory
named by MAKEFUN_OUTPUT_DIR when run outside the grader).

The pitch is a fixed, hand-written text: exactly four lines (Name, Hook,
Core loop, Why replay), at most 120 words and 800 characters, plain text.
The program validates those limits before writing, so a bad pitch can
never reach the grader. The output is fully deterministic: two runs
produce byte-identical files.

Measured on the shipped pitch: 575 characters, 108 words, 4 lines.
"""

import os
import sys

PITCH_LINES = [
    "Name: Rinse and Rest",
    "Hook: You run the only laundromat in the afterlife, where every stain "
    "is an unfinished life \u2014 wash it right and the ghost moves on; "
    "wash it wrong and it returns angrier.",
    "Core loop: In your first 30 seconds a ghost slides a mud-caked coat "
    "across the counter, you read the stain \u2014 river mud, a drowned "
    "promise \u2014 and dial the cold cycle before it sets.",
    "Why replay: Every night new ghosts queue at the door with stains you "
    "have never seen, and the memories you free join your wall; regulars "
    "return with deeper stains, and a full wall opens the last machine.",
]

# Limits from the bounty: at most 120 words, at most 800 characters.
MAX_WORDS = 120
MAX_CHARS = 800

# The four lines, in order, each carrying its label.
EXPECTED_LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def build_pitch() -> str:
    """Join the four pitch lines with single newlines, no trailing blank line."""
    return "\n".join(PITCH_LINES) + "\n"


def word_count(text: str) -> int:
    """Count words the way a plain split does: whitespace-separated tokens."""
    return len(text.split())


def validate(text: str) -> None:
    """Raise ValueError unless the pitch meets every bounty limit."""
    lines = text.rstrip("\n").split("\n")
    if len(lines) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(lines)}")
    for label, line in zip(EXPECTED_LABELS, lines):
        if not line.startswith(label):
            raise ValueError(f"line must start with {label!r}: {line!r}")
        if not line[len(label):].strip():
            raise ValueError(f"line after {label!r} must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"pitch is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    words = word_count(text)
    if words > MAX_WORDS:
        raise ValueError(f"pitch is {words} words, over the {MAX_WORDS} limit")
    if not text.strip():
        raise ValueError("pitch must not be only white space")
    # The hook must be one sentence: exactly one sentence-ending full stop.
    hook = lines[1][len("Hook:"):].strip()
    if hook.count(".") != 1 or not hook.endswith("."):
        raise ValueError("hook must be exactly one sentence")


def main() -> int:
    pitch = build_pitch()
    validate(pitch)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write straight to the destination path, never through a temp file,
    # so the grader can read it whatever user it runs as.
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(pitch)
    os.chmod(out_path, 0o644)
    print(
        f"wrote {out_path}: {len(pitch)} characters, "
        f"{word_count(pitch)} words, 4 lines"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
