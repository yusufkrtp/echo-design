# 0012: Permanent power carries over, capped by capacity

*Numbers and names as of version 1.3.*

24 October 2026. Supersedes the "no permanent power" line of
[0008](0008-options-carry-over-not-power.md) and the "currency does not buy
power" limit of [0009](0009-options-are-bought-with-currency.md) (and
point 1 of [0011](0011-fusion-cards-in-the-shop.md)). Design:
[Meta-progression](../design/08-meta-progression.md).

## Decision

1. **Whispers buy power.** Seals (Hades 2 Arcana style) are permanent cards
   unlocked and ranked up with whispers: base stats, the echo branch and
   card control.
2. **Capacity caps what a run carries.** Each seal costs capacity points
   (Grasp); a run only equips seals up to its capacity. Capacity starts at
   6 and is bought up to 20; all seals together cost ~40, so a full build
   is a choice, never "everything". Equipping is free and only changes
   between runs.
3. **Medium strength.** A fully built, maxed equip is meant to be worth
   about 40% more power, not a different game. No death defiance.
4. **Keepsakes**: one per run, bought with whispers, picked at the weapon
   screen and swappable in limbo.
5. **Nemesis's Wrath** gates maps 2 and 3 for everyone (closed testers who
   already beat Typhon included); its steps are broken with whispers once
   the map has been reached. Storage and purchase live with the unlocks;
   the in-map effect is a separate piece of work.
6. **The Daily Challenge is fair.** Seals, the keepsake and Wrath are
   switched off for that run.
7. **Applied through the in-run paths.** Seals apply once at run start
   through the same player stats in-run cards use, before the player's base
   values are recorded. Keepsakes are read where they act, so a swap in
   limbo changes them at once and nothing is baked in.

## What still holds from 0008/0009/0011

- Weapons and fusion cards are still options bought with whispers.
- One file, one save: the wallet, weapons, fusions, seals, capacity,
  keepsakes and Wrath all live in the same unlock save (0009's half-write
  argument, now with more to lose).
- Earnings are still written only at death.
- Boss rewards stay a separate in-run layer (0011 points 2-5).

## What no longer holds

- 0008: "no permanent damage, health or upgrades" and "starting a run with
  +10% damage makes the first run an incomplete game". The answer to that
  argument is the capacity cap plus Wrath: the first runs are not a weaker
  version of the game, they are the game with its gate closed.
- 0009 "Limit": "currency does not buy POWER, only OPTIONS".
- 0011 point 1: "the shop sells only options".

## Rationale

The first closed test (24 October 2026) said the opposite of the 0008
argument: with nothing permanent to buy, whispers piled up and there was no
pull to start another run (Playtest note, translated from Turkish:
"currency should unlock new upgrades ... something that pushes the player
to play again"). Hades 2's Arcana answers both worries at once: power
grows, but a capacity forces a build ("this time the echo seals"), so a new
run is a new plan, not just a stronger repeat.

## Consequences

- Save version 2 -> 3. A version 2 save keeps its balance, weapons and
  fusions; seals, capacity and keepsakes start empty and Wrath starts full.
  The maps its run log shows as reached count as seen, so a tester who
  already beat Typhon can break both Wraths at once (with whispers).
- Balance work now has a second curve: the
  [test bot](../testing/test-bot.md) measures runs with no seals and full
  Wrath, and with a maxed equip.
- A mid-run save resumes with the seals and keepsake equipped at resume
  time, not the ones the run started with (the mid-run save does not store
  them yet).
