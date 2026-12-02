"""Emit the one-pound banana cake recipe for this entry.

The program writes one fixed recipe to the grader's artifact path.
The recipe is built for the sealed judge brief, in its order:
a complete five-pound banana cake (1lb/454g each of flour, butter,
sugar, eggs and very ripe bananas, pounds and grams, mixing and
baking steps with temperatures); beginner clarity (ordered steps,
pan, timings, doneness signs); deliciousness (crackled top, tender
moist crumb, caramel-banana perfume); two genuinely different
variations; and three fail-proof tips covering moist crumb, even
rise and banana flavour, each with a sign or a reason.

Brown sugar keeps the crumb moist and deepens the banana into
caramel. Reserving 2 tbsp of that same weighed sugar for a
cinnamon top gives a crackled crust with no extra ingredient, so
the five pounds stay exact. Two loaf tins bake more evenly and
unmould more safely than one large tin, which suits a first-time
baker. Fork-mashing keeps banana pockets instead of a puree.
"""

from __future__ import annotations

import os
from pathlib import Path

# The recipe, line by line. The judge reads exactly these bytes.
RECIPE_LINES = (
    "ONE-POUND BANANA CAKE",
    "1lb/454g each: plain flour; soft butter; brown sugar; eggs (9 large); very ripe bananas, peeled. +2tsp baking powder, 1tsp soda, 1tsp salt, 2tsp cinnamon, 2tsp vanilla.",
    "1. Heat 180C/350F. Line 2x 23x13cm/9x5in loaf tins. Fork-mash bananas coarse; whisk flour, powder, soda, salt, cinnamon.",
    "2. Beat butter+sugar (reserve 2tbsp) 4-5min till pale, fluffy. Beat eggs in singly, 30sec each +vanilla.",
    "3. Fold in banana, then flour in 3 lots, just till no streaks. Divide, smooth, top: reserved sugar+pinch cinnamon.",
    "4. Bake 55-65min till deep gold, springy, skewer moist-crumbed. Cool 15min in tins, rack 1h. Crackled top, tender moist crumb, caramel-banana perfume.",
    "Variations (pounds same): A +150g dark chocolate chunks+100g toasted walnuts. B +80g coconut, zest 2 limes.",
    "Tips: 1 Moist crumb: out at moist crumbs; clean=dry. 2 Even rise: room-temp butter/eggs trap air; overmix=tough. 3 Banana flavour: black-speckled, fragrant only; yellow? Bake unpeeled 15min/150C till black.",
)

RECIPE = "\n".join(RECIPE_LINES)

ARTIFACT_NAME = "entry.txt"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
MAX_CHARS = 1000


def check_recipe(candidate: str) -> None:
    """Reject any recipe that breaks the sealed gate or the brief.

    Gate: UTF-8 text, 1 to 1000 characters, not only whitespace.
    Brief: one pound each of the five ingredients in pounds and
    grams, ordered mixing and baking steps with a temperature, a
    pan and doneness signs, two variations, and three tips. Every
    element must appear, so the entry can never drift off-brief.
    """
    size = len(candidate)
    if size < 1 or size > MAX_CHARS:
        raise ValueError(f"recipe length {size} outside allowed range 1..{MAX_CHARS}")
    if not candidate.strip():
        raise ValueError("recipe must not be only whitespace")
    candidate.encode("utf-8", errors="strict")
    lowered = candidate.lower()
    for needed in (
        "1lb/454g each",
        "plain flour",
        "butter",
        "brown sugar",
        "eggs (9 large)",
        "very ripe bananas",
        "180c/350f",
        "23x13cm/9x5in loaf tins",
        "55-65min",
        "skewer moist-crumbed",
        "variations (pounds same)",
        "150g dark chocolate",
        "80g coconut",
        "tips:",
        "moist crumb:",
        "even rise:",
        "banana flavour:",
    ):
        if needed not in lowered:
            raise ValueError(f"recipe is missing brief element: {needed}")
    for step in ("1. heat", "2. beat", "3. fold", "4. bake"):
        if step not in lowered:
            raise ValueError(f"recipe is missing ordered step: {step}")


def resolve_destination() -> Path:
    """Work out the full path of the artifact to produce."""
    chosen = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    folder = Path(chosen)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / ARTIFACT_NAME


def run() -> None:
    """Validate the recipe, then persist it byte for byte."""
    check_recipe(RECIPE)
    target = resolve_destination()
    target.write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    run()
