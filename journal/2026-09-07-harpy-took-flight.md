# Harpy took flight

*Journal entry, 7 September 2026. Numbers and names as of that date, not version 1.3.*

Replacing the Harpy sprite had been left optional in the first art pass, to be
**decided by measurement**. The measurement found three silhouette flaws:

- In the most seen direction (south, weight 5.0, coming at you) there were no
  wings, just a hunched body and two hanging arms.
- Its feet were on the ground while the sprite glided at 168 px/s without
  walking.
- The mass still read as almost square.

A fourth, silent one: the enemy definition said "the death scatter should take
the wing colour", but the sprite had no wings. The comment described a wish,
not a rule.

**The pixel-density argument fell apart.** "Make it at 128 px for density"
ignores that the node's own scale pulls the sprite scale back: across the roster
`sprite scale × body scale` is **0.80-1.38** (Eidolon 1.38, Goblin 1.26, Ker
1.15, **Harpy 1.09**, Antaeus 1.08, Cerberus 1.01, Chimera 0.86, Minotaur 0.83,
Gorgon 0.80), roughly 1:1, with Harpy in the middle. The new sprite is **64 px**;
its content went from 33×49 to 60×40. The **orientation** changed, not the size.

| Candidate (scale / offset) | Screen (south) | Why rejected |
|---|---|---|
| 1.45 / −19 | 65×44 | 65 px wings clutter the screen |
| **1.20 / −14** | **54×36** | Chosen: keeps the old screen area (1908 → 1944 px²) |
| 1.05 / −12 | 47×32 | East and west views drop to 23×35, unreadable |

The offset: the collision circle (radius 15 × 0.75) sits at the node origin.
−21 leaves it in empty air, −6.5 plants the bird on the ground; **−14** puts the
hanging talons over the circle, as the old legs were.

**A crowd test decided it.** Eleven Harpies and four Goblins side by side: the
old ones merge into one grey-purple mass you cannot count; in the new ones the
amber wing bands keep them apart even when they overlap. Filled pixels are about
the same (1067 vs 989), but drawn at 1.20 instead of 1.45, on-screen **ink drops
26%**.

**And now it flaps.** 8 directions × 4 frames. The flap plays in the walk slot,
because the animation slot is a **contract**, not anatomy. Unlike Antaeus
(frames aligned on the foot line), the "feet" here are talon tips that move per
frame, so frames are aligned to the **body centre**, and the canvas grew
symmetrically from 64 to 74 to absorb the offsets. All 40 images share one
16-colour palette. The smoke check checks the frames.
