#!/usr/bin/env python3
"""Kitchen Perfumery entry: a beginner DIY perfume recipe inspired by the
publicly known notes of Black Opium. Writes the recipe text to entry.txt.
"""

import os

ENTRY = """Black Opium inspired perfume: 50 g batch, about 60 ml, 9% scent (light eau de toilette).

Buy each scent as a 10% dilution in perfumer's alcohol, so any 1 g kitchen scale can weigh it: vanilla absolute 11 g, cedarwood oil 7 g, coffee absolute 6 g, jasmine absolute 5 g, orange blossom absolute 5 g, patchouli oil 5 g, pear accord 4 g, pink pepper oil 2 g, plus 5 g perfumer's alcohol. Total 50 g, holding 4.5 g neat scent.

Zero a clean 100 ml glass bottle on the scale, add cedar, patchouli, vanilla and coffee, then jasmine, orange blossom, pear, pink pepper and the extra alcohol. Cap, shake gently, label with the date. Rest in a dark, cool cupboard 3 weeks, shaking every few days, until coffee and vanilla lead; still sharp, rest another week.

Safety: flammable, keep from flame and eyes, never on broken skin. Stay under each supplier's limit for skin use. Before wearing, patch test inside one elbow for 24 hours; stop if redness or itching appears.
"""


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
