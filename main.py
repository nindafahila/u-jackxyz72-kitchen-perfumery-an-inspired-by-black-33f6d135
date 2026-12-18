#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe.

Writes one beginner DIY perfume recipe to <output>/entry.txt.
The blend is original, built only from the publicly known notes:
top pink pepper, pear and orange blossom; heart black coffee and
jasmine; base vanilla, patchouli and cedar. Coffee and vanilla lead,
the white flowers soften them, pear and pink pepper give the bright
opening, and patchouli with cedar anchor the dry-down. Scent oils
total 4.5 g in 25.5 g perfumer's alcohol: a 30 g batch at 15%
strength, every amount weighable on a 0.1 g kitchen scale.

Deterministic, standard library only, no network. Outside the
grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Black Opium-inspired kitchen perfume (original blend from its "
    "public notes). Makes 30 g, about 35 ml, at 15% strength.\n"
    "Weigh the scent oils (4.5 g total): top - pink pepper oil 0.2 g, "
    "pear accord 0.4 g, orange blossom absolute 0.5 g; heart - black "
    "coffee CO2 extract 1.2 g, jasmine absolute 0.6 g; base - vanilla "
    "absolute 1.0 g, patchouli oil 0.3 g, cedarwood oil 0.3 g. "
    "Plus perfumer's alcohol 25.5 g.\n"
    "1) In a clean glass bottle, add base, then heart, then top; "
    "swirl 1 minute.\n"
    "2) Add the alcohol, cap, shake 30 seconds, label with the date.\n"
    "3) Macerate 3 weeks in a cool, dark cupboard, shaking gently "
    "daily for the first week; rest 1 more week to cure, then filter "
    "into a spray bottle if cloudy. Smell weekly on a paper strip, "
    "not skin, until the coffee-vanilla heart settles.\n"
    "Safety: patch-test first - dab a little on your inner elbow, "
    "wait 24 hours, and do not use it if skin reddens or itches. "
    "Keep away from eyes, broken skin and flames; cosmetic-grade "
    "materials only."
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # /output is the grader's mount (root-owned, mode 0777): write
    # inside it, never chmod it - that raises EPERM as user 65534.
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
