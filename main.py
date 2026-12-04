#!/usr/bin/env python3
"""Funniest Late Excuse (v2): one sentence, written to /output/entry.txt.

The excuse is assembled from parts so the punchline lands in the final clause:
an elevator that needs counselling, and a narrator too polite to walk away.
"""
import os

OPENING = "Sorry I'm late"
SETUP = "the elevator asked for my opinion on its life choices"
PAYOFF = "I couldn't just leave it hanging"

LINE = f"{OPENING} — {SETUP}, and {PAYOFF}."

# Self-check the competition gate before writing: 1-199 chars, one sentence.
assert 1 <= len(LINE) <= 199, f"entry {len(LINE)} chars, outside 1-199 gate"
assert LINE.count(".") == 1, "entry must be a single sentence"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
