[![competition](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/vickyair1/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/vickyair1/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

# One Pound, One Perfect Banana Cake — ONE-POUND BANANA CAKE

An entry for [make.fun's "One Pound, One Perfect Banana Cake"](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5): one complete classic banana cake built on one pound each of flour, butter, sugar, eggs and very ripe bananas, capped at 1000 characters and judged pairwise on completeness, beginner clarity, deliciousness, variations and tips.

## The recipe

> ONE-POUND BANANA CAKE
> 1lb/454g each: plain flour; soft butter; brown sugar; eggs (9 large); very ripe bananas, peeled. +2tsp baking powder, 1tsp soda, 1tsp salt, 2tsp cinnamon, 2tsp vanilla.
> 1. Heat 180C/350F. Line 2x 23x13cm/9x5in loaf tins. Fork-mash bananas coarse; whisk flour, powder, soda, salt, cinnamon.
> 2. Beat butter+sugar (reserve 2tbsp) 4-5min till pale, fluffy. Beat eggs in singly, 30sec each +vanilla.
> 3. Fold in banana, then flour in 3 lots, just till no streaks. Divide, smooth, top: reserved sugar+pinch cinnamon.
> 4. Bake 55-65min till deep gold, springy, skewer moist-crumbed. Cool 15min in tins, rack 1h. Crackled top, tender moist crumb, caramel-banana perfume.
> Variations (pounds same): A +150g dark chocolate chunks+100g toasted walnuts. B +80g coconut, zest 2 limes.
> Tips: 1 Moist crumb: out at moist crumbs; clean=dry. 2 Even rise: room-temp butter/eggs trap air; overmix=tough. 3 Banana flavour: black-speckled, fragrant only; yellow? Bake unpeeled 15min/150C till black.

997 characters, inside the sealed 1–1000 gate. Brown sugar keeps the crumb moist and deepens banana into caramel; reserving 2 tbsp of that same weighed sugar for a cinnamon top gives a crackled crust with no extra ingredient, so the five pounds stay exact. Two lined loaf tins bake evenly and unmould safely for a first-time baker, fork-mashing keeps banana pockets instead of a puree, and every timing carries a sign to look for: pale and fluffy, no streaks, deep gold and springy with a moist-crumbed skewer. The variations pull in opposite directions — dark chocolate with toasted walnuts against coconut with lime — while the tips cover moist crumb, even rise and banana flavour, ending in a rescue for yellow bananas.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic) writes exactly that recipe to `/output/entry.txt`. It asserts the sealed gate first: 1–1000 characters of UTF-8, not only whitespace, with the five pounds in pounds and grams, the temperature, pan, doneness signs, both variations and all three tips present.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
