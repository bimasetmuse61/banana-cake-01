"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to /output/entry.txt.
Pure standard library, deterministic, no network access.
"""

import os

RECIPE = (
    "ONE-POUND BANANA CAKE\n"
    "Heat oven to 350F (175C). Grease and flour a 10-inch Bundt pan.\n"
    "Beat 1 lb (454 g) soft butter and 1 lb (454 g) sugar 5 min until pale "
    "and fluffy. Beat in 1 lb (454 g) eggs (about 9 large), one at a time. "
    "Mash 1 lb (454 g) very ripe black-skinned bananas with 1 tsp vanilla; "
    "stir in.\n"
    "Sift 1 lb (454 g) flour with 1 tsp baking soda and 1 tsp salt; fold in "
    "gently in two goes, until no dry streaks show.\n"
    "Pour in and bake 55-65 minutes, until a skewer comes out clean and the "
    "top springs back. Cool in the pan 15 minutes, then turn out. "
    "A golden, buttery crumb, dense yet tender, deep with banana.\n"
    "VARIATIONS: 1) Chocolate: fold in 100 g dark chocolate chips. "
    "2) Spiced walnut: add 1 tsp cinnamon and 100 g chopped walnuts.\n"
    "TIPS: 1) Moist crumb: stop mixing at the last dry streak; overmixing "
    "dries it. 2) Even rise: room-temperature eggs and butter; do not open "
    "the oven before 45 minutes. 3) Banana flavour: use only black-spotted "
    "bananas; pale ones taste of nothing."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
