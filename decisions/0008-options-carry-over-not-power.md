# 0008: Options carry over between runs, not power

*Numbers and names as of version 1.3.*

**Status: partly superseded by [0009](0009-options-are-bought-with-currency.md)
(18 September 2026).** The core, "options carry over, not power", still
holds. The unlock rule (use a weapon to unlock it) and the claim "no
currency, ever" are replaced: weapons are now bought with currency.
**Later superseded on power as well by
[0012](0012-permanent-power-capped-by-capacity.md) (24 October 2026).**

No permanent **power** carries over between runs: no permanent damage,
health or upgrades. The only thing that carries over is an **option**:
which weapon a run can start with. Weapon choice moved out of the in-run
upgrade pool to the start of the run.

## Rationale

The run log's own design note said "this is not meta-progression and never
will be". The sense of progress in this game is built inside a single run
(upgrades, boss rewards, echoes accumulating). Carrying power between runs
would race that curve with a second one and turn the first run into a "not
yet unlocked" game.

That argument is against **power**, not **options**. Starting a run with
+10% damage makes the first run an incomplete game; unlocking a third
weapon does not, since power stays the same and only the way you play
varies.

In-run weapon choice had two problems: it came around second 40, before the
player knew the pool, and cards were random, so the weapon you wanted to
try might never show up.

## Consequences

The starting weapon is **not** a separate code path: it is the opener card
from the pool. At run start the game applies that card and records it as
taken, so for the rest of the run the weapon behaves as if it had been
picked at second 40. This also locks the barrel group, so no second weapon
is offered during the run.

A new weapon must be added in **two** places: its opener card in the pool
and the list of unlockable weapons. If they drift apart the game does not
crash; the weapon just never unlocks. The smoke check checks this.
