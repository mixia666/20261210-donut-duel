#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head.

Writes one head-to-head donut recipe duel to /output/entry.txt and
prints it to stdout. A classic glazed champion faces a brown-butter
maple challenger; both share one foolproof dough, so a first-time
baker can cook either recipe tonight with no guesswork.
"""

import os

PARAGRAPHS = [
    "DONUT DUEL: two recipes, one winner.",
    """A - CLASSIC GLAZED (the champion)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 10g salt, 2 eggs, 240ml warm milk (38C), 60g soft butter. Knead 8 min till smooth; rise 1 hr till doubled. Roll 1.5cm thick, cut 8cm rings; rest 30 min. Fry at 180C, 60 sec a side, till golden. Glaze: 200g icing sugar, 60ml milk, 1 tsp vanilla; dip warm, set 10 min.""",
    """B - BROWN-BUTTER MAPLE CRUNCH (the challenger)
Dough: A's dough plus 1 tsp cinnamon and 40g brown sugar kneaded in. Same rise, roll, rest and fry as A. Glaze: 80g butter browned 3 min, 120g icing sugar, 60ml maple syrup, pinch of salt; dip, sprinkle 40g toasted pecans, set 10 min.""",
    "Verdict: B wins - the same foolproof dough, deeper flavour, crunch in every bite.",
]

ENTRY = "\n\n".join(PARAGRAPHS)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
