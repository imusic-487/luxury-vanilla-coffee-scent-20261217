"""Write a short vanilla-coffee room scent recipe to entry.txt."""

import os
from pathlib import Path

RECIPE = """Velvet Vanilla-Coffee Simmer Pot
Ingredients: 750 ml water; 30 g whole coffee beans, lightly cracked; 1 vanilla pod, split, seeds scraped; peel of 1/2 orange in 4 strips, no pith; 8 g cocoa nibs; 3 cracked cardamom pods; 0.5 g fine sea salt.
1. Toast beans with orange peel in a dry small pan over medium heat 90 seconds, shaking, until glossy.
2. Add water, vanilla pod and seeds, cocoa, cardamom, salt. Bring to a bare simmer, never a boil.
3. Simmer uncovered on lowest heat 30 minutes, topping up with hot water; rest 10 minutes off heat.
Scent: espresso crema folded into vanilla bean, candied orange, soft cocoa, a whisper of cardamom - plush, never bitter.
Room scent only: do not drink or apply to skin; never leave unattended; discard after use.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
