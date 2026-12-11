# 0011: Fusion cards in the shop; boss rewards are a separate layer

*Numbers and names as of version 1.3.*

25 September 2026. Two design notes were decided together: upgrades
"syncing" and fusing with each other, and the design of the whispers shop
(both 24 September). A still-open item from 4 September came back in the
same discussion, that boss rewards should be abilities that change the play
style, and the decision split into three layers.

**Later:** point 1 was superseded by
[0012](0012-permanent-power-capped-by-capacity.md) (24 October 2026).

## Decision

1. **The shop sells only options**
   ([0008](0008-options-carry-over-not-power.md) and
   [0009](0009-options-are-bought-with-currency.md) stand). Shelves:
   weapons and fusion cards. No permanent power.
2. **Fusion card** (like Hades's duo boons, not an "evolution"): when two
   parent cards are both at level 2 or higher, a third, single-level card
   enters the pool. The parents stay. A single-level parent (weapon opener,
   Second Pistol) only needs to have been taken.
3. Fusions appear **only on level-up and only by chance**: no guarantee,
   never on the boss screen.
4. **Unlocking:** three are open from the start (the ones reachable with
   the base weapon), five are bought with whispers in the shop. A locked
   fusion's recipe is visible in the shop.
5. **Boss rewards become a separate layer.** **Done (27 September 2026):**
   after each boss, one of three options: the echo path (the old boon), the
   Narcissus path (the boss's own power) and a trade-off from a shared
   pool. Trade-offs can remove the echo completely (an echo-less,
   player-driven build) or change its shape (few but strong / many but
   weak). The rare card screen is gone; the 50% heal stays.

## Rationale

The shop had nothing to sell besides weapons, and fusions had no "unlock"
moment; linking them fills both, and future weapons (Lightning, Scythe,
Laser) go on the same shelf.

Putting fusions on the boss screen was considered and dropped: the boss
screen would try to do two jobs at once. Level-up = cards and fusions,
boss = decisions that change the play style.

A trade-off that removes the echo **deliberately bends** the boss-reward
rule "boss rewards go to the echo, because the echo is the game's
signature": some runs are meant to be echo builds, others fully
player-driven. The measurement tools do not yet model echo-less balance;
that branch gets built together with the trade-offs.

## Consequences

- Fusions are defined in one place. The free/price list sits with the
  unlocks; a dedicated check catches the two drifting apart.
- The save version **did not change**: a fusions field was added to the
  unlock save, defaulting to an empty list.
- Icons are built from the two parents' icons.
- Texts (names, descriptions, shop title) are placeholders and will be
  rewritten.
