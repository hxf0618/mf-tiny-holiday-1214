#!/usr/bin/env python3
# Revision: shortened the celebration script so the whole holiday,
# name included, fits comfortably inside the 140-character cap.
"""Invent a tiny holiday for today: a name plus how to celebrate it.

The brief caps the entry at 140 characters, so each draft had to carry
both halves in one breath. The winner names a guilt almost everyone
carries -- the ancient unanswered text -- and the celebration is the
smallest possible ritual that discharges it.
"""

import os
import sys

MAX_CHARS = 140

# (line, instant recognition, ritual is doable today, charm) -- 0-5 each.
CANDIDATES = [
    ("National Leftover-Fries Day: reheat three fries, eat them at the fridge, declare dinner officially finished.", 4, 5, 3),
    ("Second-Coffee Forgiveness Day: make the extra cup and apologise to absolutely no one for it.", 4, 5, 3),
    ("Unanswered-Text Amnesty Day: reply 'haha sorry, just saw this' to one ancient text and feel zero guilt.", 5, 5, 5),
    ("Houseplant Apology Day: water the one you have been ignoring and say sorry out loud, like it helps.", 4, 5, 4),
    ("Take-the-Long-Way Day: walk one extra block for no reason and call it a parade of one.", 3, 5, 4),
    ("Sock Reunion Day: finally match the lonely socks in the drawer and retire the true orphans with honours.", 4, 4, 4),
]


def pick(candidates):
    """Return the highest-scoring holiday that fits the gate."""
    valid = []
    for line, *scores in candidates:
        name, sep, ritual = line.partition(":")
        if sep and name.strip() and ritual.strip() and len(line) <= MAX_CHARS:
            valid.append((sum(scores), line))
    if not valid:
        raise ValueError("no candidate has a name, a ritual, and fits")
    return max(valid)[1]


def main():
    line = pick(CANDIDATES)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    else:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
