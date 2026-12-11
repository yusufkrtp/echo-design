# 0003: The upgrade cap is tied to "when", not "how many times"

*Numbers and names as of version 1.3.*

A power-growth simulation measured it: the ratio of player power to enemy
durability drifted **278×** by second 300, and Antaeus died in 1.2 seconds
at second 90 (target 30-40 s). The problem was not a missing maximum level
but that it asked the wrong question. Sharp Tip being unlimited is right;
being unlimited in the first minute is wrong.

Two tunables were added: **free levels** (how many levels are free at the
start) and the **gate interval** (then one more level every how many
seconds). The cap at second t is `free levels + t / gate interval`, working
together with the card's maximum level (whichever is smaller).

The full measurement is in the journal entry
[Time gate](../journal/2026-09-06-time-gate.md).

## Consequences

- The gate does not bypass rarity, it applies to it too: the level headroom
  check reads the time cap, so an early Legendary card does not take three
  levels at once.
- A card at its gate **never appears** in the pool; showing it but not
  letting it be picked reads as broken.
- Even the first level of Warming Barrel is not free (it does not appear
  before second 65): it is the only exponential upgrade in the pool.
- Saturated upgrades leave the pool. The real harm was not taking a weak
  card but the lower chance of seeing a good one.
