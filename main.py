#!/usr/bin/env python3
"""The Coco Mademoiselle Copycat Perfume Recipe Contest — make.fun entry.

Writes one short DIY inspired-by perfume recipe to /output/entry.txt.
Deterministic: the same text every run, stdlib only.
"""

import os

RECIPE = (
    "Sunlit Patchouli - a Coco Mademoiselle-inspired spray (30 ml)\n"
    "Need: 30 ml glass spray bottle, 24 ml perfumer's alcohol (or "
    "190-proof vodka), 1 tsp distilled water, pipette, oils below.\n"
    "1. Base first: patchouli 14 drops, vanilla 10, white musk 8, vetiver 5.\n"
    "2. Heart: May rose 14 drops, jasmine 12, lychee fragrance oil 6.\n"
    "3. Top last, so it stays bright: Sicilian (sweet) orange 12, bergamot 10.\n"
    "4. Add alcohol, then water. Cap, roll gently, rest 48 hours in a dark "
    "cupboard, rolling once daily.\n"
    "5. Test on paper, then wrist. Too earthy? +3 orange. Too sweet? "
    "+2 bergamot. Patch-test first; keep from flame.\n"
    "The trick: building base-to-top locks the warm patchouli-vanilla trail "
    "under a fresh citrus veil - sparkling first, elegant for hours."
)


def main() -> None:
    # Gate self-check: the sealed scorer only accepts UTF-8 text of
    # 1-800 characters, and not only white space.
    assert 1 <= len(RECIPE) <= 800, "recipe must be 1-800 characters"
    assert RECIPE.strip(), "recipe must not be only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
