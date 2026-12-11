# Difficulty and pacing

*Numbers and names as of version 1.3.*

**Difficulty comes from power, not numbers.** The problem with the first enemy
caps (200, then 110) was **how fast they filled**: the spawn interval hit its
floor at 70 s and the map was always full. That killed the signature mechanic.
Always running, you never stand by your echo and never see it work. A cap of 55
then made the game **easier**: the build grew exponentially, difficulty
linearly. The current model: reasonable numbers, **growing power**, **growing
variety**.

- **Enemy cap:** `24 + t × 0.26`, at most **110** from time alone, +5 per Curse
  level.
- **Spawn interval:** `0.95 − t × 0.007`, floor **0.55 s**.
- **Enemies per wave:** `1 + t / 40`.
- **Difficulty multiplier:** `1.0 + t / 100 + Curse × 0.30` (1.0 at 0 s, 2.0 at
  100 s, 3.4 at 240 s). Enemy **health** and **XP** scale fully, **damage** by
  35% of the increase.
- **Roster shift:** 140 s after a type opens, its spawn weight drops to 45%.

Safeguards: wanderers beyond 1950 px are removed; when the cap is full, room is
made for current types (at most 3 per wave, or every kill would be replaced
instantly); **no waves while a boss lives**; and a 30 s breather between
bosses.

## The first minute

**The first minute was sped up** after a playtest note: "the first minute is
extremely slow". Three numbers pointed the same way (a wave gap of 1.15 s, one
enemy per wave for 55 s, a cap of 18 that never filled), and the roster held
one type for 45 s. What never changes feels slow. The fix: wave gap 0.95 s,
decay 0.007, +1 enemy every 40 s, starting cap 24, growth 0.26, and **the
unlock chain moved earlier**. Above all, the Eidolon now arrives at 42 s: the
first echo is born at 12 s, and before the change nothing threatened it for a
full minute.

**The problem was distance, not count.** Spawning used a 1050 px circle: a
Goblin spawned above the player walked **5.4 s** before appearing on screen,
and on a 20:9 phone (half-width 1067 px) side spawns appeared **inside** the
screen. Spawns now sit a margin **outside the visible rectangle** (read from
the actual viewport), growing from 90 to 260 px. See
[The first minute: distance](../journal/2026-09-05-first-minute-distance.md).

## The cap was filling late

With a maximum of 70, the cap filled at 177 s and the game stopped intensifying
after minute 3. At **110** it fills at ~331 s. See
[The cap was filling late](../journal/2026-09-08-cap-was-filling-late.md).

## Measuring the roster

A roster simulation answers what the pacing simulation cannot: **how many
seconds each enemy type spends on screen**. Spawn weight is the chance to
*spawn*, not what you see. The simulation runs the game's own spawn loop and
type picker; only the player is invented. Measurement tools that copy
constants drift silently, so the simulations read the game's own constants.

**Kills by type.** Every enemy death is counted by type. Echidna picks which
children to birth from this tally, and the death screen's breakdown line shows
what the run was made of.

## Camera

The camera shows a 1707 × 960 world (zoom 0.75): the same visible **area** as a
portrait layout, only wider, so side arrivals show early and top arrivals late.
Any closer, and the echo's ten-second lap left the screen.
