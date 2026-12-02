#!/usr/bin/env python3
"""Write the Golden Salted-Yolk Crab Fried Rice recipe to entry.txt.

Reads $MAKEFUN_OUTPUT_DIR (falling back to /output) and writes the
final recipe as UTF-8 text. Python 3.13, standard library only.
"""

import os

RECIPE = """GOLDEN SALTED-YOLK CRAB FRIED RICE

Rice: 3 cups cold day-old jasmine rice, grains apart.
Sauce: 1 tbsp light soy, 1 tsp fish sauce, 1/2 tsp sugar, 1/4 tsp white pepper.
Protein: 150 g lump crabmeat; 3 salted yolks, steamed 8 min, mashed.
Egg: 2 eggs, beaten. Veg: 4 garlic chives (2 cm); 1 chilli, sliced.
Aromatics: 3 garlic cloves, minced; 8 curry leaves; 2 tbsp oil.

1. Wok on max heat 2 min till smoking; add oil.
2. Fry garlic, curry leaves, chilli 20 sec till fragrant.
3. In go the eggs; scramble 30 sec into ribbons.
4. Add rice; press and toss 2 min till smoky.
5. Stir in yolk paste and sauce; toss 1 min till gold.
6. Fold in crab and chives; toss 30 sec, kill heat, serve with a lime wedge.

Variations: prawns or chicken for crab; spring onion + sweetcorn for chives.
Tips: (1) Cold day-old rice only - warm rice clumps. (2) One batch, smoking-hot wok. (3) Sauce on the wok edge, never the rice."""


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of
    # 1 to 1000 characters, not only white space.
    n = len(RECIPE)
    if not 1 <= n <= 1000:
        raise SystemExit(f"RECIPE is {n} characters; gate requires 1-1000")
    if not RECIPE.strip():
        raise SystemExit("RECIPE is only white space; gate requires real text")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {out_path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
