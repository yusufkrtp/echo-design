# Knockback slows walking instead of adding to it

*Journal entry, 6 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest note: *"We should discuss removing bullet knockback."*

Measured with a knockback simulation: the complaint was right, and the cause was
broader. Knockback was **added on top of** walking, so an enemy's net speed could
go **negative**:

| Enemy (speed) | 0 shots/s | 4.5 (start) | 6.5 | 13.4 |
|---|---|---|---|---|
| Goblin (105) | 105 | 33 | 8 | **−41** |
| Harpy (168) | 168 | 96 | 71 | 22 |
| Minotaur (68) | 68 | **−4** | −29 | −78 |
| Gorgon (60) | 60 | **−12** | −37 | −86 |
| Antaeus (70) | 70 | **−2** | −27 | −76 |

Lock threshold (the fire rate at which the enemy cannot advance): Gorgon 3.7 ·
Minotaur 4.2 · **Antaeus 4.4** · Chimera 5.4 · Empusa 6.4 · Goblin 7.4.

**4.5 is the player's starting fire rate**, so from the first second the whole
slow, heavy part of the roster was locked:

1. *"You don't need to move."*
2. **The boss could never get close.** The time gate had cut DPS, but not the
   lock.
3. **The roster doctrine broke.** Minotaur ("can you read its position") and
   Gorgon ("what do you do when you can't escape") ask nothing if they cannot
   reach you.

Knockback **erased slow enemies** instead of punishing fast ones. The fix
changes what knockback does:

**(1) Knockback cuts walking.** Walking speed is multiplied by
`1 − knockback ÷ max knockback`. The hit reaction (a brief pause) stays, with no
lasting loss of position and no negative net speed.

**(2) A knockback scale per enemy type**, so "heavy" is true in the rules:

| Enemy | Knockback scale | Slowdown at 6.5 shots/s |
|---|---|---|
| Goblin / Harpy | 1.00 | 46% |
| Eidolon | 0.85 | 39% |
| Ker | 0.80 | 37% |
| Empusa | 0.70 | 32% |
| Cerberus | 0.60 | 28% |
| Chimera | 0.35 | 16% |
| Minotaur | 0.30 | 14% |
| Gorgon | 0.25 | 11% |

**(3) Bosses are never pushed** (scale 0 by default): a boss shoved around by
bullets contradicts what a boss is. Companions' **hard push** does not move
bosses either. Real pushes remain where pushing is the mechanic (Talos's Bronze
Ring, the "clear space" burst of Amalthea's Aegis): pushes of strength 1.5× or
more keep true knockback.

Result: **no enemy gets locked any more.** The smoke check guards all three
decisions.
