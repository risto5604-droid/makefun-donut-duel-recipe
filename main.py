#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

A complete, beginner-friendly donut recipe for 1 kg of high-protein
(bread) flour, enriched with Greek yogurt and skim milk powder for
a full 185 g of protein per batch — about 8 g protein per donut —
at about 56% true hydration. Exact baker's-percentage amounts, a
5-minute milk-powder bloom step, kneading / proofing / frying steps
with times and temperatures, the signature brown-butter maple glaze
(100 ml maple syrup, 180 g icing sugar, spoon-coating consistency
test) with flaky salt as Glaze 1 and a classic vanilla glaze as the
no-maple-syrup fallback, and three fail-proof tips.

Writes the recipe to entry.txt inside MAKEFUN_OUTPUT_DIR (or /output).
"""

import os
import sys
from pathlib import Path

RECIPE = """DONUT DUEL: THE 1 KG HIGH-PROTEIN RECIPE
========================================

24 donuts, a full 185 g of protein — about 8 g a donut — dipped in
brown-butter maple. The glaze sets into a thin mahogany shell that
shatters under the salt flakes, and the crumb beneath stays warm
and tender.

This is the batch to make when the whole house smells like a bakery and
nobody can wait for the glaze to set. The dough is enriched the honest
way: high-protein flour plus Greek yogurt and skim milk powder, so the
batch carries about 185 g protein — roughly 8 g protein per donut —
and the crumb stays warm and tender under the salt flakes while the
edges fry up amber and nutty. Yield: about 24 donuts.

INGREDIENTS — THE DOUGH
------------------------
- 1000 g high-protein (bread) flour
- 10 g instant yeast
- 150 g sugar
- 16 g fine salt
- 2 large eggs (about 100 g)
- 400 ml whole milk, lukewarm
- 150 g non-fat Greek yogurt
- 40 g skim milk powder
- 120 g unsalted butter, softened
- 2 tsp vanilla extract
- Frying oil, for a pot deep enough to float the donuts

Skim milk powder binds water; it does not add it.

METHOD
------
1. Bloom the milk powder. Whisk the 40 g skim milk powder into the
   400 ml lukewarm milk and leave it for 5 minutes. The powder
   blooms, sweetens and softens the crumb — that is its whole job
   in this dough.
2. Mix the dry ingredients. In a large bowl, whisk together the
   1000 g flour, 10 g instant yeast, 150 g sugar and 16 g fine salt
   until evenly combined.
3. Add the wet ingredients. Pour in the bloomed milk, add the
   150 g non-fat Greek yogurt, crack in the 2 eggs and add the 2 tsp
   vanilla extract. Stir until a shaggy dough forms and no dry flour
   remains.
4. Knead. Knead for about 8 minutes until the dough comes together
   and starts to smooth out.
5. Add the butter. Add the 120 g softened butter a little at a time,
   kneading until each piece disappears before adding the next. Keep
   kneading for about 10 more minutes, until the dough is smooth,
   elastic and passes the windowpane test: stretch a small piece thin
   enough to see light through it without tearing.
6. Bulk proof. Shape the dough into a ball, cover the bowl and let it
   rise for 60-90 minutes at warm room temperature, until doubled
   in size.
7. Shape. Roll the dough out to 1.5 cm thick on a lightly floured
   surface. Cut out donuts with a donut cutter (or a wide glass and a
   small bottle cap for the holes). Re-roll the scraps once.
8. Final proof. Place the donuts on floured trays, cover loosely and
   let them rise for 30-45 minutes, until puffy. Use the poke test,
   not the clock: press a fingertip gently into a donut — the dent
   should spring back slowly. If it springs back fast, give it more
   time; if it stays dented, it has gone too far.
9. Fry. Heat the oil to 175-180 C. Fry 2-3 donuts at a time for
   60-90 seconds per side, until deep amber on both sides with nutty,
   amber edges. Lift out with a slotted spoon and drain on a wire
   rack, never on paper towels — paper traps steam and makes the
   bottoms soggy.

WHY THIS WORKS
--------------
True water: milk 400 ml at ~87% water (348 g) + yogurt 150 g at
~80% (120 g) + eggs 100 g at ~75% (75 g) + butter 120 g at ~16%
(19 g) = about 562 g water — about 56% true hydration against the
1000 g flour. Skim milk powder binds water; it does not add it. At
~56% true hydration, this dough is soft and supple rather than
stiff — easy to knead, easy to roll, and it fries up light instead
of dense.

GLAZE 1 — Brown-Butter Maple with Flaky Salt
---------------------------------------------
Brown 60 g butter in a small pan over medium heat, swirling often,
until it turns nutty and amber — about 2-3 minutes. Take it off the
heat at once so it does not burn. Whisk the brown butter with
100 ml maple syrup, 180 g icing sugar and 1/2 tsp flaky sea salt
until smooth and glossy. The glaze should coat the back of a spoon,
and the ribbon should hold for 2 seconds before dissolving — if it
runs off the spoon, whisk in icing sugar a spoonful at a time. Dip
the tops of the donuts, let the excess drip off, and leave to set
for 10 minutes. The nutty butter and salty sweet maple make this
the glaze people ask about.

GLAZE 2 — CLASSIC VANILLA (IF YOU HAVE NO MAPLE SYRUP)
-------------------------------------------------------
Whisk 200 g icing sugar with 3-4 tbsp milk and 1 tsp vanilla until
smooth and pourable. Dip each donut while it is still slightly warm,
let the excess drip off, and set on the rack until the glaze turns
matte. This is the fallback for when there is no maple syrup in the
cupboard.

For a third everyday option instead, toss warm donuts in
cinnamon sugar: 100 g sugar mixed with 2 tsp cinnamon.

THREE FAIL-PROOF TIPS
---------------------
1. Use a thermometer. Oil below 170 C makes greasy donuts; oil above
   185 C burns the outside while the centre stays raw. The sweet spot
   is 175-180 C, every single time.
2. Do not over-proof. The poke test, not the clock, decides when a
   donut is ready to fry. Over-proofed donuts collapse in the oil and
   soak it up like a sponge.
3. Fry in small batches and never crowd the pot. Too many donuts at
   once crashes the oil temperature, and every donut in the pot turns
   greasy. Patience is the cheapest ingredient in this recipe.

Serve warm, with the glaze just set and the crumb still warm and
tender under the salt flakes. They will not last the hour.
"""


def main() -> int:
    # Gate: the recipe must contain the key numbers and both glazes.
    assert "1000" in RECIPE, "recipe missing 1000 g flour"
    assert "175" in RECIPE, "recipe missing 175 C frying temperature"
    assert "150 g sugar" in RECIPE, "recipe missing 150 g sugar"
    assert "Greek yogurt" in RECIPE, "recipe missing Greek yogurt"
    assert "Brown-Butter Maple" in RECIPE, "recipe missing brown-butter maple glaze"
    assert "GLAZE 1 — Brown-Butter Maple" in RECIPE, "signature glaze must be Glaze 1"
    assert "bloom" in RECIPE, "recipe missing milk-powder bloom step"
    assert "56% true hydration" in RECIPE, "recipe missing true-hydration derivation"
    assert "100 ml maple syrup" in RECIPE, "maple glaze must use 100 ml maple syrup"
    assert "180 g icing sugar" in RECIPE, "maple glaze must use 180 g icing sugar"
    assert "185 g of protein" in RECIPE, "recipe must lead with 185 g protein"
    assert "crisp" not in RECIPE, "forbidden descriptor crisp still present"
    assert "crackly" not in RECIPE, "forbidden descriptor crackly still present"
    assert "crackling" not in RECIPE, "forbidden descriptor crackling still present"
    assert "cloud" not in RECIPE, "forbidden descriptor cloud still present"
    assert "57%" not in RECIPE, "stale 57% hydration figure still present"
    assert "cloud-soft" not in RECIPE, "forbidden descriptor cloud-soft still present"
    assert "crackly-edged" not in RECIPE, "forbidden descriptor crackly-edged still present"
    assert "golden" not in RECIPE, "bare descriptor golden still present"
    assert "8 g protein" in RECIPE, "recipe missing 8 g protein per donut"
    assert "120 g unsalted butter" in RECIPE, "recipe missing 120 g butter"
    assert "CLASSIC VANILLA" in RECIPE, "recipe missing vanilla glaze"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(RECIPE, encoding="utf-8")

    # Read it back and verify the write round-tripped intact.
    written = out_path.read_text(encoding="utf-8")
    assert written == RECIPE, "entry.txt does not match the recipe"
    assert "175-180 C" in written, "entry.txt missing frying temperature"

    print(f"Wrote {len(RECIPE)} characters to {out_path} (verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
