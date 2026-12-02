"""Smoky miso-butter fried rice -- make.fun program/v1 entry.

Writes one complete fried rice recipe (the upgrade: a miso-butter glaze
over a wok-crisped rice crust) to /output/entry.txt.
"""

import os
from pathlib import Path

RECIPE = """SMOKY MISO-BUTTER FRIED RICE (2 cups cold cooked rice)

Sauce: 1 tbsp white miso, 1 tbsp soy, 1 tsp honey, 1 tsp rice vinegar, 1 tsp sesame oil -- whisk.
Also: 150g chicken thigh, 2 eggs, 1 cup peas and carrots, 3 spring onions, 3 garlic cloves, 1 tsp grated ginger, chilli crisp, butter.

1. Heat 1 tbsp oil in a wok on high, 1 min. Fry chicken 3 min; push aside.
2. Scramble eggs 30 sec; set aside.
3. Fry garlic, ginger, onion whites 20 sec.
4. Add rice, press flat, leave 90 sec untouched -- bottom crisps and smokes.
5. Pour in sauce, toss hard 2 min until glistening.
6. Fold in egg, chicken, peas, carrots; 1 min more. Off heat, stir in butter and chilli crisp; top with greens.

Variations: halloumi instead of chicken, or a fried egg, yolk runny, on top.
Tips: (1) Cold day-old rice stays separate -- warm rice clumps. (2) Don't stir the first 90 seconds -- the crust is where the smoke lives. (3) Sauce after the rice crisps, never before, or the grains steam and go soggy."""

OUTPUT_NAME = "entry.txt"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_NAME
    target.write_text(RECIPE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
