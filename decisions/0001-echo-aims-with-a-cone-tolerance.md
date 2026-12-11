# 0001: The echo does not decide; it aims with a cone tolerance

*Numbers and names as of version 1.3.*

The echo replayed its recorded shot directions exactly, and since the world
had moved on in the meantime it dealt only 7-12% of total damage.
Measurement (an echo hit simulation, 180 s, 4 play styles) showed the
problem was aim, not power. A **50° cone tolerance** was chosen: the
recorded direction stays, and a bullet locks onto an enemy only if one is
inside that direction's cone.

## Options considered

- **Full re-aim** (69-84% hit rate): rejected. It would turn the echo into a
  turret and make "record a good ten seconds" meaningless.
- **Rotate at birth**: dropped, it made some play styles worse.
- **Doubling the echo's power ratio**: that would just hit empty space twice
  as hard.
- **30° cone**: 15-25% share; 50° gives 17-30% at the same cost.

## Consequences

The aim range of 620 px is not arbitrary; it comes from bullet range
(0.62 s × 950 px/s ≈ 590 px). Locking onto an unreachable target is worse
than the recorded direction. The recording's quality stays an input: a
recording facing the wrong way still hits empty space. If this limit goes,
the game's core sentence goes with it.
