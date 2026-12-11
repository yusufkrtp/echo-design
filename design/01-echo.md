# The echo

*Numbers and names as of version 1.3.*

The game keeps recording **your last 10 seconds**. Every 12 seconds the
recording comes alive: the same path, the same shots at the same moments. The
echo makes **no decisions** — it does not pick targets or plan, it reads the
ledger. The depth comes not from the echo's intelligence but from how well you
played those ten seconds.

| Rule | Value | Why |
|---|---|---|
| Birth power | **45%** of the player's | It supports, it doesn't play the game for you |
| Fading | 15% every 5 s (proportional) | So echoes don't pile up and take over |
| Lifetime | 40 s | Forces you to make fresh recordings |
| Recording length | 10 s | Change it and the whole feel of the game changes |
| At once | **3** | Shows the mechanic without covering the screen; the Many Echoes card raises it to 4 / 5 / 6 |
| Where it plays | The real coordinates of the recording | An echo holds a place ([decision 0002](../decisions/0002-the-echo-is-a-position.md)) |
| Aim | Recorded direction, **50° cone tolerance** | See below |

Power curve: `0.45 → 0.38 → 0.33 → 0.28 → 0.24 → 0.20 → 0.17 → 0.14 → gone`.
An echo copies your damage **at the moment it is born**; if you get stronger
later, it stays the you of the moment it was recorded. The cap used to be 5,
and the card that raises it meant nothing — the player already had a crowded
past.

**Aim.** Replaying the recorded shot directions did only 7–12% of total
damage, because the world had moved on; the problem was aim, not power. The
echo keeps the recorded direction and locks onto an enemy only inside that
direction's 50° cone (aim range 620 px, about the bullet range). Full
re-aiming was rejected — it would turn the echo into a turret. Measurements:
[decision 0001](../decisions/0001-echo-aims-with-a-cone-tolerance.md).

## The echo is a position, not an escort

The echo is not anchored to the player: it replays the recording where you
actually made it. In a closed arena every point is a place, so an echo can
*hold* one.

| Rule | Value | Why |
|---|---|---|
| Refresh | Within 150 px of an echo, its age rewinds at rate 2.0 | Net gain 1 s per second. Fading stays: a position needs upkeep |
| Crowd penalty | Each other echo within 170 px multiplies power by 0.74 | Standing still stacked ~96% of echoes in one circle. Five stacked = 0.30 each; two apart beat five stacked |
| Visit reward | Entering an echo's range buffs it ×1.55 for 5 s | Edge-triggered: leave and come back. It rewards walking a line of positions, not sitting in one |
| Cap victim | The **stalest** echo, not the oldest | Deleting by birth order punished exactly the player who paid for upkeep |

The penalty cuts power instead of blocking births: blocking would steal the
player's recording. The visit reward isn't a card because the complaint was
"moving has no reward" — a debt of the game, not of an optional card. The cap
victim isn't silently deleted, it **detonates**, scaled to its faded power.
→ [The echo became a position](../journal/2026-09-07-echo-became-a-position.md) ·
[Position crowding](../journal/2026-09-10-position-crowding.md)

## What the echo did is visible

Two channels: a **turquoise damage number** — your echo hit *just now* — and a
**death-screen line** — your echo did this much *this run*, with a percentage,
because "143 kills" says nothing and "31%" does. Turquoise is already the
echo's colour everywhere else. **A third channel is left out on purpose.**
Echo damage accumulates separately on each enemy, or the merged number's
colour would lie. Counted as echo: echo bullets, the Styx Ring, echo blasts;
companions are not.

## Echo trail

The recording used to be invisible — when the echo was born you didn't
recognise your own lap. Now the last ten seconds are a line on the map:
exactly what the echo is about to replay.

| Rule | Value | Why |
|---|---|---|
| Colour | The echo's turquoise | The trail and the ghost it becomes must match |
| Tail → head | Alpha 0.05 → 0.26 | Which end is "now" reads without an arrow |
| Point cap | 110 | The ledger has 60 rows a second |
| Minimum | 60 frames | **Same** as the birth threshold: a trail means an echo can be born |
| Layer | Just above the ground | Information layer, under everything that moves |

It brightens and pulses **1.5 s** before a birth: a steady glow says
"something is there", a pulse says **"something is about to happen"**. At the
birth it flashes white — the birth sound says *something happened*, the flash
says *what*. The HUD shows the same countdown (`Echoes: 2 · 4.3s`); when an
Eidolon drains an echo, it gives way to `⚠ DRAINING`: urgent threat beats
planning.

## Detonate Echo

Fading was one-way, so it was a **tax**. The **DETONATE ECHO** button at the
top right turns every living echo into a blast: an old echo is no longer
"about to end" but **waiting to be spent**.

| Rule | Value | Why |
|---|---|---|
| Damage | **14×** the bullet damage at birth | Same rule as the rest of the echo |
| Scale | Proportional to current power | A faded echo hitting full would make detonating free |
| Radius | **210 px** (1.4× the Styx Ring if larger) | Bigger than Ker's 105: a mechanic's payoff, not an enemy trap |
| Cooldown | **None** | The cost is the echo: detonating a fresh one throws away 40 s of shooting |
| Scope | **All at once** | One by one is micro-management; all at once is a bomb you keep |
| Return | **One fresh echo immediately**, timer reset | See below |

The game said "record a good ten seconds" but a fixed timer decided *which*
ten seconds — a good lap was luck, not an action. Now the button says: spend
your past, write a new one. **However many you detonate, you get one back**,
so five fresh echoes for one is still a bad trade and the question survives;
its answer becomes "do I seal this moment now?". The timer resets or the
button would give two.

The button moved from bottom centre (where the eye lives in a crowd) to the
top right. "Detonate" replaced "Break": one says what you lose, the other what
you gain. It hides with no echo and shows how many it will spend. PC:
**Space**. On maps 2 and 3 it gains more meanings — it breaks Drakaina's eggs,
denies Echidna's births, turns Polyphemus's eye (and draws his blind charge)
and is the only thing that pierces Typhon's armor (see
[Bosses](04-bosses.md)).
