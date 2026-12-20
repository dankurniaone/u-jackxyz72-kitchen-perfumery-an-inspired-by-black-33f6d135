"""Kitchen perfumery entry: beginner perfume inspired by Black Opium notes.

Writes the recipe text to entry.txt in each output location that is
available: $MAKEFUN_OUTPUT_DIR, /output, and ./output. Each write is
guarded so one unwritable location does not stop the others.
"""

import os

ENTRY = """Black Opium-inspired kitchen perfume (50 g, ~55 ml)

Buy these as ready-made 10% dilutions (perfumer's alcohol or DPG):
Base: vanilla absolute 8 g, Atlas cedarwood oil 3 g, patchouli oil 2 g
Heart: coffee absolute 6 g, jasmine absolute 4 g, orange blossom absolute 3 g
Top: perfumery pear accord 4 g, pink pepper oil 2 g
Perfumer's alcohol: 18 g

Total 50 g, holding 3.2 g scent material: about 6.4% scent, light eau de toilette.

Weigh on a kitchen scale into a clean 100 ml dark glass bottle, base then heart then top, alcohol last. Cap, swirl, label with date and ingredients.

Rest cool and dark 3 to 4 weeks, shaking gently daily in week one, then leave still. Let sediment settle and pour off the clear perfume.

Patch test: mix 2 drops perfume with 8 drops perfumer's alcohol, dab inside elbow, wait 24 hours. Wash off and do not use if it itches or reddens.

Flammable, external use only. Keep off eyes and broken skin, away from flame and children. Check each supplier safety sheet first."""


def write_entry(directory):
    try:
        os.makedirs(directory, exist_ok=True)
        path = os.path.join(directory, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        return path
    except OSError:
        return None


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))

    written = []
    for target in targets:
        path = write_entry(target)
        if path and path not in written:
            written.append(path)

    for path in written:
        print(f"wrote {path} ({len(ENTRY)} chars)")
    if not written:
        raise SystemExit("could not write entry.txt to any output location")


if __name__ == "__main__":
    main()
