# The reward is not as strong as the boss itself

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest note: *"once Antaeus is beaten and his power passes to our echoes, it
should be weaker, and it shouldn't slow us down anymore."*

[Gaia's Wound](2026-09-07-gaias-wound.md) handed Antaeus's area denial to the
player one-to-one: free on every echo spawn, constant, and a slow field of **the
same strength** as the boss's. Cracked ground now depends on who opened it:

| | Antaeus's crater | Echo trail (reward) |
|---|---|---|
| Enemy | 0.55 | **0.85** |
| Player | 0.80 | **1.00** (no slow at all) |

**The player no longer limps in their own echo's trail.** The reason for slowing
in the crater was "the wound you opened also ruins your escape room"; that cost
is right for the *fight*, because there you open the crater to hold the boss and
make a choice. After the fight the trail drops by itself on every echo spawn: no
choice, only a penalty.

**Not zeroed for enemies (0.85).** The reward must have an effect; otherwise what
stays with you after the fight is just a visual. But Antaeus's ground is still
the heaviest ground.

The chain can break silently, so it is checked in two places: the smoke check
tests the multipliers' *behaviour* (the speed difference), and a map-transition
simulation checks end to end that the multipliers are actually **written** into
the trail when an echo spawns.
