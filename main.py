#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun bounty entry.

Writes one banana cake recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run, no input, no randomness, no
network. Standard library only.

The recipe: a complete classic five-pound banana cake — 1 lb (454 g) each of
flour, butter, sugar, eggs and very ripe bananas — with ordered mixing and
baking steps, times and temperatures, a pan and doneness signs a first-time
baker can follow, two genuinely different variations, and three fail-proof
tips that between them cover a moist crumb (never overmix once the flour is
in), an even rise (cream butter and sugar until truly pale — the beaten-in
air does the lifting) and a banana flavour that comes through (black-spotted,
soft bananas only). 992 characters, ASCII only, so the gate's character
count and the tie-break's byte count agree.
"""

import os
from pathlib import Path

ENTRY = (
    "One-Pound Banana Cake\n"
    "1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (8), "
    "very ripe bananas (about 4, mashed).\n"
    "Heat oven to 180C (350F); butter and flour a 23 cm tin. Cream butter "
    "and sugar 4 min until pale and fluffy. Beat in eggs one at a time, "
    "stir in bananas and 1 tsp vanilla. Fold in flour, 1 tsp baking "
    "powder, 1/2 tsp salt; stop when no flour shows. Bake 55-60 min until "
    "deep gold and a skewer comes out clean. Cool 10 min in tin, then on "
    "a rack.\n"
    "Warm, it is tender, buttery, edges caramelised, banana flavour deep "
    "and toasty, the kitchen smelling of brown sugar.\n"
    "Variations: fold in 100 g dark chocolate chips and cinnamon; or use "
    "brown sugar for half the sugar and top with banana slices and honey.\n"
    "Tips: use black-spotted, soft bananas - underripe fruit stays bland. "
    "Cream butter and sugar until truly pale - that beaten-in air is what "
    "lifts the cake evenly. Never overmix once flour is in - stop at the "
    "first streak-free spoonful or the crumb turns tough and dry."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
# not only white space. Refuse to write anything that would fail it.
assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
