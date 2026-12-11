# Antaeus and three-headed Cerberus: real sprites

*Journal entry, 7 September 2026. Numbers and names as of that date, not version 1.3.*

Two placeholders were replaced. **Rule: bosses and large creatures need a canvas
above 128 px**, since some roster members are already bigger than that
(Minotaur is 97×135).

**Antaeus.** 180×180, content 170 px. The silhouette is in the body: sloping
shoulders, a small head sunk between them, huge fists. From afar it reads as
"the thing that hits" and is not confused with Minotaur. Dry grass on the
shoulder carries the link to Gaia.

The first version came out **gold**, which breaks the roster rule (gold and
light tones belong to Narcissus's palette), so it was recoloured: gold hues
(20-70°) pulled into clay (18-32°), purple shadows turned brown, and the
brightest highlights desaturated so white lines read as **cracks**, not polish.
Palette 49 → 16 colours (the roster uses 7-29).

| Measure | Before | After | Reference |
|---|---|---|---|
| Luma mean | 65.6 | **65.1** | ground 36.5 (p90 47.9) |
| Luma p90 | 131.2 | **105.5** | Narcissus 246.2 |

Luma was left alone: the ground's p90 is 48, so the boss does not sink into it.
The problem was **hue**, not brightness.

**Cerberus.** Made from a three-headed reference pose, in 8 directions. The
heads read in six directions; in the east and west profiles they overlap, which
was accepted rather than fanning the heads out in an unanatomical way.

**That acceptance failed on the phone.** Playtest note: *"you can only tell
Cerberus has 3 heads when it walks down."* The heads sit **in one plane**: only
the south view shows the fan; east and west merge into one head, and from the
north they hide behind the body.

**The fix was not a new sprite (8 Sept)**, which would risk the same problem.
Instead the game draws three small flame wisps **above** the silhouette, in the
same fan whatever the facing (the number of wisps is a per-type value, not a
hardcoded "3"). The mark is **iconic, not anatomical**: the player needs "there
are three heads", not their exact shape. Each wisp pulses in its own phase so
they read as three creatures.

**Both sprites keep the placeholder's screen size.** Sprite scale and offset
were **solved** from the old screen height and foot point, not guessed:

| | Screen height | Foot (from node centre) | Scale old → new | Offset old → new |
|---|---|---|---|---|
| Antaeus | 184.8 px | 30.8 px | 0.7 → **0.54** | −42 → **−56** |
| Cerberus | 62.8 px | 14.04 px | 0.8 → **0.75** | −10 → **−17** |
| Cerberus Head | 38.6 px | 6.65 px | 0.95 → **0.89** | −13 → **−20** |

Antaeus's new ratio (−56/85 = **−0.67**) landed on the roster's humanoid ratio
(−0.66), computed independently, so the ratio really is a rule. The body scale
(2.0) did not change: it is a **gameplay** value that also sizes the collision
circle. A sprite change is not a balance decision.
