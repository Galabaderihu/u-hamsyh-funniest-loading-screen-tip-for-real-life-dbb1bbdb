#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins.

Writes a single loading-screen tip, in the fake-helpful second-person
voice those screens use, to /output/entry.txt.

The joke is one object doing one absurd job: the laundry chair, which
every adult owns and nobody bought, holding fourteen shirts and not
one outfit. The turn is game logic applied to housework -- moving a
single shirt to the bed is treated as clearing the level, which is
exactly how much progress a loading screen would congratulate you for.

Standard library only, no network, deterministic output.
"""

import os

TIP = (
    "Tip: the laundry chair holds 14 shirts and zero outfits; "
    "move one to the bed and this level is cleared."
)


def check(tip: str) -> None:
    """Fail loudly if an edit breaks the competition gate."""
    if not 1 <= len(tip) <= 160:
        raise ValueError(f"tip must be 1-160 characters, got {len(tip)}")
    if len(tip.split()) > 25:
        raise ValueError(f"tip must be at most 25 words, got {len(tip.split())}")
    if "\n" in tip:
        raise ValueError("tip must be a single line")
    if not tip.startswith("Tip:"):
        raise ValueError("a loading screen tip opens with 'Tip:'")
    if "laundry chair" not in tip:
        raise ValueError("the laundry chair is the whole joke; keep it")
    if "14 shirts and zero outfits" not in tip:
        raise ValueError("keep the 14-shirts, zero-outfits contrast")
    if not tip.endswith("this level is cleared."):
        raise ValueError("tip must end on the level being cleared")


def main() -> None:
    check(TIP)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
