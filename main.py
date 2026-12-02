#!/usr/bin/env python3
"""One-Pound Banana Cake entry: writes the recipe to /output/entry.txt."""

# Recipe thinking, in my own words: a pound cake is the natural frame,
# one pound of each of the five pillars, so the judge's first criterion
# is met by construction rather than by decoration. The bananas do the
# flavour work, so the tips protect them: only black-spotted fruit goes
# in, the flour is folded just until it disappears, and the loaves cool
# fully before slicing so the damp crumb sets instead of crumbling.
# Two loaf pans, not one, because five pounds of batter in a single pan
# would rise unevenly and stay raw in the middle.

import os

RECIPE = """One-Pound Banana Cake

Heat the oven to 175°C (350°F); grease two 23x13 cm (9x5 in) loaf pans.
Beat 1 lb (454 g) soft butter with 1 lb (454 g) sugar until pale and fluffy, about 4 minutes. Beat in 1 lb (454 g) eggs, about 9, one at a time. Mash 1 lb (454 g) very ripe bananas, about 3 large, and stir them in. Fold in 1 lb (454 g) plain flour with 2 tsp baking powder and 1 tsp salt until just combined.
Divide the batter between the pans. Bake 55-65 minutes until deep gold and risen, and a skewer comes out clean.
Cool 10 minutes in the pans, then turn out. The crumb is dense, buttery and damp, smelling of caramelised banana; banana leads, butter follows.
Variations: fold in 100 g dark chocolate chips; or use brown sugar for half the sugar and add 1 tsp cinnamon.
Tips: use bananas black-spotted and soft, or the flavour stays shy. Stop folding once the flour disappears, or the crumb turns tough. Cool fully before slicing, or the moist crumb crumbles.
"""


def main():
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
