# The echo became a position

*Journal entry, 7 September 2026. Numbers and names as of that date, not version 1.3.*

The map boundary invalidated the reasoning behind anchoring the echo to the
player. The old rule's stated reason was: *"The map is an empty plane, so
absolute coordinates mean nothing anyway."* On an unbounded plane an echo cannot
hold a place; in a closed arena every point is a place.

**The echo is no longer anchored to the player.** It replays its recording at
its real coordinates, where you left it: a position. The old behaviour stays
available as a setting.

**Refreshing** (range 150 px, rate 2.0): within an echo's range its age runs
backwards, a net gain of 1 s per second. Fading **stays**; without it echoes
would pile up and play for you, and the pressure to record fresh would vanish. A
position needs *upkeep*, so you have to move around the map. Age cannot go below
0. These are desk numbers, **not yet measured on the phone**. While refreshing,
the echo and its life ring turn white; absorption (red + shake) draws over it,
since danger must win over good news.

**Arena clamping** at birth (a recording from before a map transition could land
outside the arena: unreachable, unrefreshable) and during replay (a path
recorded against the edge can spill over). The birth sound now plays at the
echo's position, since the echo is no longer born at the player.

### Who goes when the cap is full (7 Sept)

When the echo cap was full (5 at the time, +1 per Crowded Past; now 3), the
oldest-**born** echo was removed. Refreshing split birth order from age, so the
position you had fed for three minutes, the **freshest**, was deleted
**first**: refreshing broke its promise to the player who paid the upkeep.

1. **The victim is the stalest, by age.** The rule is a pure function, so the
   smoke check tests the rule itself with real echoes, not a copy.
2. **It breaks instead of vanishing.** Silent removal made a far echo disappear
   with no feedback. The design rule for rewards (*a mechanic you can't see
   doesn't exist for you*) applies to losses too. The break blast scales with
   current strength and the victim is the most faded, so the blast is nearly
   empty and does not water down Detonate Echo.

**Sound only, no shake.** Detonate Echo shakes the screen because it is a
*choice*; a shake every ~10 s from a counter would cheapen it. To check on the
phone: the echo-birth and echo-break sounds play in the same frame; is it muddy?

### Measurement: hit rate did not come out as expected

An echo hit-rate simulation, new "position, 50° cone" mode (180 s, 30 enemies).
The expectation "a fixed position removes direction drift" was **partly wrong;
it splits by play style:**

| Style | Before (50° cone) | After (position, 50° cone) |
|---|---|---|
| Tight circling | 53% hits, 30% damage share | **81% hits, 39% share** |
| Circle | 49%, 29% | 50%, 30% |
| Stop-and-go | 17%, 17% | **2%, 3%** |
| Straight flight | 0%, 0% | 2%, 10% |

Positions **reward tight circling** and **punish stop-and-go**: stop 3 s, run
3 s, and the echo hits empty air behind you. Not a bug: the echo no longer
follows you, and "where did I record" matters for the first time. Open balance
question: barrel heat rewards stop-and-go, and that style now gets almost
nothing from echoes. Options, after phone play: a larger refresh range, or a
small aim tolerance for refreshed echoes.

### Rejected ideas

- **"Echoes buff the player."** The choice (map control vs power nearby) already
  exists: a far echo holds ground, a near one gives fire support, echo auras,
  companion feeding and refreshing. A buff would make the answer always "keep it
  close".
- **"A single echo following you."** It would kill the rules of
  Echidna, Typhon and Eidolon and four cards, and clash with the companions.
  Having several echoes is the game's only positional choice.
- **"A character who steals the gods' power."** Rejected: it would move the game
  away from its core. Boss rewards will feed **into the echo system** instead,
  each thickening the core rather than adding a system beside it.

Related decision record:
[0002: the echo is a position](../decisions/0002-the-echo-is-a-position.md).
