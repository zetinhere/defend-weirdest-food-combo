#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single line defending a weird food combination to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The program writes NOTHING inside the repository at run time: the
grader runs the repo read-only, so all output goes to /output only.
"""

import os
from pathlib import Path

LINE = (
    "Soy sauce on vanilla ice cream is salted caramel that took the "
    "scenic route through Tokyo \u2014 the umami deepens the sweet instead "
    "of fighting it, and one spoonful converts the doubters."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
