# Position crowding: the same spot cannot be held twice

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest notes:

> *"if you play this game without moving at all, you just win. if you move,
> things get way harder and there's no reward for it."*

> *"not moving and doing Mneme's echo build is way too broken: echo kills hover
> around 80% all the time."*

### First, the measuring tool: a stance simulation

None of the existing tools looked at this axis: the power and pistol simulations
have **no position**, the heat simulation takes the stand/walk ratio as an input
(assuming the answer), and the performance run moves an immortal player along
one circular route. The new tool runs the game itself: two builds from real
playtest runs (Spread Shot + Amalthea, Assault Rifle + Mneme's echo branch) ×
two stances.

**Time-to-death as a metric failed three times and was dropped.** Rooted 14.3 s /
roaming 35.6 s, then 33.3 / 45.7 s after fixing the flee policy, while real
playtests last **3:30-4:20**. It measured **the skill of the scripted policy**,
not balance: one bad decision ends a run, so the number tracks policy quality far
more than balance.

Instead: **the player is immortal, the run has a fixed length, and performance is
read from rates**: damage taken per second (the cost of the stance), kills per
second (its reward), echo share, average heat. Same crowd, same build, same
length; only the stance differs.

For the first 90 seconds **both arms flee** (warm-up): for a fair comparison both
have to start from the same level and build, and the complaint is about the
*finished* build anyway. Bosses are off: while a boss lives the game halves the
crowd quota, and the boss's kill speed depends on the arm, so the two arms would
not see the same crowd (exactly the performance run's "boss fight that never stops"
bug).

> The roaming arm's policy is a sum of three forces (push from enemies, a tangent
> to the crowd, edge avoidance), but it reads no telegraphs and picks no
> positions. So the roaming numbers are a **lower bound**; the tool measures the
> roaming arm against itself. The rooted arm is reality itself: doing nothing
> takes no skill.

### Measurement: the culprit was geometry, not a card

| | Rooted echo build | Roaming echo build |
|---|---|---|
| Echoes on screen | 6.8 | 4.4 |
| **In refresh range** | **6.5 (96%)** | **0.0** |
| Echo share of kills | 88% | 30% |
| Average barrel heat | 1.00 | 0.01 |

A standing player's recording produces a standing echo, so five echoes, the
player, Mneme's aura and five Styx Rings **all fit inside the same circle.** That
is where the multiplication happens. Nerfing Mneme's echo branch would treat the
symptom; the stacking itself is the source.

The table says a second thing: in the roaming arm, echoes in range is **exactly
zero**. A moving player could never reach refresh at all; the position mechanic
worked as if designed for a single stance.

### The rule

Every echo near an echo (within 170 px) trims that echo's power by a factor of
**0.74**. Measured: single **0.450** / pair **0.333** / stack of five **0.135**.
Piling five echoes in one spot is weaker than setting up two in separate places:
**stretch your line** is not advice but the maths itself.

[Decision 0002](../decisions/0002-the-echo-is-a-position.md) stands: a position
is still an immovable position. What changed is that positions have to be
*separate places*.

**Power is trimmed; spawning is not blocked.** Blocking the spawn would steal the
player's recording and break the sentence *"record a good ten seconds"*. The
recording always spawns; a second copy in the same spot just does not do the same
work. The penalty is gradual, so it says *"this spot is already held"*, not *"you
did it wrong"*.

**It is shown on screen:** a dashed ring (31 px). The lifetime ring is
**continuous** (time flows), this one **dashed** (the spot is shared), with one
segment per overlapping echo. Left silent it would be a hidden tax (as when
rarity's only on-screen sign was text colour, which the phone caught).

**A dying echo holds no spot.** Removal is deferred to the end of the frame, so
without this check Detonate Echo would penalize its fresh echo with **the dead
ones** for a frame.

The scan runs every 0.25 s: it grows quadratically with echo count, and minute
5-6 stutter is already a known problem.

### Result: the axis flipped

Spread Shot build (90-300 s window, median):

| | Rooted before | Rooted after | Roaming before | Roaming after |
|---|---|---|---|---|
| Damage taken/s | 76.5 | **145.5** | 25.0 | 28.8 |
| Kills/s | 16.4 | 11.0 | 8.1 | **14.5** |
| Echoes in range | 5.2 | 4.8 | 0.1 | 0.8 |

The roaming arm is now both safer **and** kills more. The cost of standing still
now outweighs its reward.

> **Lesson:** when you copy a policy from another tool, you also copy *what that
> tool measures*. The performance run's circular route was brought here and broke
> the experiment; there the player is immortal, so a bad route broke nothing.

**To check on a phone:** does the dashed ring read in a crowd, or blend with the
lifetime ring? Can a five-position line actually be stretched on a phone, or did
the mechanic kill the echo build? And the echo branch's kills per second are still
low: the penalty landed, but **a reward for moving** has not been added yet.
