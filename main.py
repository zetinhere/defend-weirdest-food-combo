#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single line defending a weird food combination to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The program writes NOTHING inside the repository at run time: the
grader runs the repo read-only, so all output goes to /output only.

Why this combo works (the flavor logic behind the line): soy sauce
brings umami and salt, vanilla ice cream brings sweet cream. Salt is
the classic sweetener's amplifier -- it makes sweet taste sweeter --
and umami adds a savory depth that plain salted caramel never reaches.
The defense below is built from those three beats: the surprising
pairing, the bridge (umami deepens the sweet instead of fighting it),
and the payoff (one spoonful converts the doubters).
"""

import os
from pathlib import Path

# The combo being defended: (savory/weird ingredient, sweet base).
COMBO = ("soy sauce", "vanilla ice cream")

# The three beats of the defense, assembled in order.
PREMISE = "{weird} on {base} is salted caramel that took the scenic route through Tokyo"
BRIDGE = "the umami deepens the sweet instead of fighting it"
PAYOFF = "one spoonful converts the doubters"


def build_defense() -> str:
    """Assemble the one-line defense from its flavor-logic beats."""
    premise = PREMISE.format(weird=COMBO[0], base=COMBO[1])
    # The line opens the sentence, so it starts with a capital letter.
    premise = premise[0].upper() + premise[1:]
    line = f"{premise} \u2014 {BRIDGE}, and {PAYOFF}."
    # Guard the bounty gate: exactly one line, 1-199 characters.
    if "\n" in line or not 1 <= len(line) <= 199:
        raise ValueError(f"defense line violates the gate: {len(line)} chars")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_defense(), encoding="utf-8")


if __name__ == "__main__":
    main()
