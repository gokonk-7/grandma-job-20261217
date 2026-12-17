#!/usr/bin/env python3
"""Explain a modern job to grandma in one sentence of at most 25 words.

The field will reach for the worn-out lines: cloud engineers rent
"someone else's computer", data analysts "make spreadsheets confess",
prompt engineers "argue with a robot". Grandma has heard those, and
half of them never say what the person actually does all day.

This entry picks a job whose whole point is grandma herself. A UX
designer's real work is moving app buttons until real fingers find
them, and the joke is the race every grandma knows: finger versus
reading glasses. The job is named, the work is plain, and the laugh
lands on one read because she is the test the designer is trying
to pass.
"""

import os
import sys

# (line, clear_job, laugh, relatable, original, economical) -- 0..10,
# scored against the judge's brief, in its order.
CANDIDATES = [
    (
        "Grandma, I'm a UX designer: I move app buttons until your "
        "finger finds them before your glasses do.",
        10, 10, 10, 9, 10,
    ),
    (
        "Grandma, I'm a cybersecurity analyst: I stop computer "
        "thieves, mostly by begging adults not to click 'free prize'.",
        10, 9, 9, 8, 9,
    ),
    (
        "Grandma, companies pay me to post photos online and "
        "apologize in the comments when strangers argue under them.",
        9, 9, 8, 8, 9,
    ),
    (
        "Grandma, I fly shopping bags through the sky by remote "
        "control, like a kite that brings milk and apologizes to birds.",
        8, 9, 8, 9, 8,
    ),
    (
        "Grandma, I test video games for a living, finding broken "
        "doors before children throw controllers at them.",
        9, 8, 8, 7, 9,
    ),
    (
        "Grandma, I keep other people's photos in a warehouse I "
        "can't visit, then panic when the invisible roof leaks.",
        7, 8, 7, 8, 8,
    ),
]

WEIGHTS = (5, 4, 3, 3, 2)  # clear_job, laugh, relatable, original, economical


def gate_ok(line: str) -> bool:
    """Mirror the gate plus the brief: 1..200 chars, one sentence, <=25 words."""
    if not (1 <= len(line) <= 200):
        return False
    if not line.strip() or "\n" in line or "\r" in line:
        return False
    if len(line.split()) > 25:
        return False
    if line.count(".") != 1 or not line.endswith("."):
        return False
    line.encode("utf-8")
    return True


def score(candidate) -> int:
    return sum(w * s for w, s in zip(WEIGHTS, candidate[1:]))


def main() -> int:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    entry = ranked[0][0]
    assert gate_ok(entry), "winning line fails the gate"
    assert all(gate_ok(cand[0]) for cand in CANDIDATES), "a candidate fails the gate"
    assert len(entry.split()) <= 20, "winning line is not tight enough"
    # One sentence only: the colon carries the explanation, the single
    # full stop carries the punchline, and nothing trails after it.
    assert entry.count(":") == 1, "winning line lost its job/explanation split"

    # Write the entry FIRST, before any audit output.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")

    print(f"wrote {out_path} ({len(entry)} chars, {len(entry.split())} words)")
    print(entry)
    print("\ncandidate audit (clear/laugh/relatable/original/economical):")
    for cand in ranked:
        print(f"  {score(cand):3d}  {cand[1:]}  gate={gate_ok(cand[0])}  {cand[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
