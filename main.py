#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes one funny one-sentence late excuse (<= 199 chars) to
/output/entry.txt. Stdlib only. The excuse is baked in as a constant:
the excuse is the entry, the program just delivers it deterministically
and self-checks the gate (one sentence, 1-199 chars, not only
whitespace) before writing.
"""

import os
import sys

EXCUSE = (
    "Sorry I\u2019m late \u2014 the office coffee machine promoted itself "
    "to my manager and held me in a performance review about my punctuality."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the house gate: 1-199 chars, one sentence, not whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 199 limit" % len(text))
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be a single sentence on one line")
    if text.strip().count(".") != 1 or not text.strip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return True


def check_originality(text):
    """Refuse if the excuse reuses a premise already crowded in the field.

    Titles on the bounty page show geese, elevators/lifts, Roombas,
    GPS weddings, mimes, parrots, goats and keycards are heavily used,
    so this entry uses a fresh premise (the coffee machine as manager)
    and must mention none of them.
    """
    lowered = text.lower()
    banned = (
        "goose", "elevator", "lift", "roomba", "gps", "wedding",
        "mime", "parrot", "goat", "keycard",
    )
    for phrase in banned:
        if phrase in lowered:
            raise ValueError("entry reuses a crowded premise: %r" % phrase)
    return True


def main():
    check_gate(EXCUSE)
    check_originality(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    # Round-trip verification: read back what was written and re-check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    check_gate(written)
    if written != EXCUSE:
        raise ValueError("round-trip mismatch: written text differs")
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
