#!/usr/bin/env python3
"""Write the v2 fried rice recipe to /output/entry.txt.

v2 hook: charred corn + gochujang + brown butter -- a sweet-heat,
nutty finish over a wok-crisped rice crust. Distinct from v1's
miso-butter angle (crowded in round 1).
"""
import os

RECIPE = """CHARRED CORN & GOCHUJANG FRIED RICE (2 cups cold cooked rice)

Sauce: 1 tbsp gochujang, 1 tbsp soy, 1 tsp honey, 1 tsp rice vinegar, 1 tsp sesame oil -- whisk.
Also: 150g lap cheong, 2 eggs, 1 cup corn, 3 spring onions, 3 garlic cloves, 1 tsp ginger, 2 tbsp butter.

1. Heat 1 tbsp oil in a wok on high 1 min. Fry lap cheong 2 min; push aside.
2. Add corn; leave 1 min untouched until edges char. Set aside.
3. Scramble eggs 30 sec; set aside.
4. Fry garlic, ginger, onion whites 20 sec.
5. Add rice, press flat, leave 90 sec untouched -- bottom crisps and smokes.
6. Pour in sauce, toss hard 2 min until glistening.
7. Fold in egg, lap cheong, corn; 1 min more. Off heat, melt butter until nutty-brown; drizzle over, top with greens.

Variations: swap corn for kimchi, or top with a fried egg, yolk runny.
Tips: (1) Chill rice overnight -- warm rice clumps. (2) Leave rice alone the full 90 sec -- the crust is the smoke. (3) Sauce only after the crust forms, or grains steam soggy.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
