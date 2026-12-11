# 0009: Options are bought with currency

*Numbers and names as of version 1.3.*

[0008](0008-options-carry-over-not-power.md)'s core stays: no permanent
**power** carries over between runs; the only thing that carries over is
an **option**, which weapon a run can start with. This record only replaces
0008's **unlock rule** and its "no currency, ever" sentence.

Old rule: if you **use** a weapon in a run, it unlocks permanently, for
free. New rule: weapons are **bought with currency** (whispers). Using a
weapon no longer unlocks anything.

**Later:** the "Limit" below was superseded by
[0012](0012-permanent-power-capped-by-capacity.md) (24 October 2026).

## Rationale

1. The design goal: weapons are unlocked with a currency earned at the end
   of a run, not by picking them once and then always starting with them.

2. The "unlocks when used" rule went unnoticed in the 18 September 2026
   phone run. All content (Typhon included) unlocked in a single run, yet
   the permanent unlocks and new additions were never noticed. The reward
   never reached the player: unlocking was a silent side effect, not a
   decision.

3. After Typhon, the run continuing forever gave nothing back. Currency
   fills that gap: kills and boss count keep flowing until death, so
   farming after Typhon means something.

## Limit

Currency **does not buy POWER**, only **OPTIONS**. That no weapon is
stronger than another is a **design intent**, not a measured result; the
start-weapon simulation that was supposed to measure it was never built.
The 18 September 2026 phone data questions the intent: two runs with the
Assault Rifle died after Antaeus (best 03:34), while a switch to Buckshot
the same day lasted 10:46 and killed every boss. That is one run with a
learning effect, so it is an open question, not proof. It is now
measurable: the run log records which weapon each run used. If power
becomes purchasable, what 0008 rejected comes back; this limit also holds
for Phase 2 (limbo/NPCs).

## Consequences

- The wallet (the balance) is not a separate system; it lives with the
  unlocks. The balance and the list of bought weapons are written to the
  same file in one save. With two files, one could be written without the
  other, and the player would pay without getting the weapon, or the
  reverse.
- Earnings are written **only at death**. A player who quits a run to the
  menu earns nothing; consistent with
  [0004](0004-one-run-maps-are-its-sections.md) ("a run is not split").
  Mid-run saving is covered by
  [0010](0010-mid-run-save-splits-the-session.md).
- The prices and the earning rates (a divisor on kills, a fixed amount per boss)
  were calibrated from **one** run (18 September 2026: 9648 kills,
  6 bosses). They are to be reviewed after the next phone run.
- Old saves (format version 1) are kept: in version 1 the unlocked list is
  read and treated as owned, and the balance starts at 0. Taking away
  weapons a player unlocked by use in the 0008 era because of a version
  bump would turn a fix into a punishment.
