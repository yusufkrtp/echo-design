# Heating at a position: the barrel fills from two sources

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

The stance simulation found an average barrel heat of **0.01** for the roaming
player. That is not a balance problem but **a closed-off mechanic**: for a moving
player, the second half of the Assault Rifle did not exist.

And it grew the same day. [Position crowding](2026-09-10-position-crowding.md)
plus the visit reward turned the rest of the game towards *"roam"*, but heat
still said *"never move"*. **When two mechanics point in opposite directions, the
player cannot play both**: a rifle player cannot tour their positions, a roaming
player cannot heat the rifle.

**Heat now fills from standing still *or* from being within an echo's refresh
range.** The question widened from *"can you stand still"* to **"can you hold
on"**: a player fleeing through empty ground still cools down (the cost stays),
while one circling between their own positions can keep the barrel hot.

The rifle's identity holds: the weapon that sells *"continuity"* still sells
continuity; rooting is just no longer the only way to get it. And the mechanic
ties into the game's **signature**: nothing changes for a player without echoes,
and a player who builds echoes gains a second route.

**The echo's own heat follows the same rule.** Otherwise the recording would lie:
a player keeping the barrel hot by touring positions would produce a recording
that plays back with a cold barrel.

### Position visits added to the tool, as a measurement fix

The first policy only fled and never visited its positions (echoes in range
**0.0**): a property of **the tool**, not the game. A fleeing policy cannot
measure the visit reward or heating at a position. The policy now heads for the
**oldest** position, with a pull weaker than fleeing (a visit with an enemy at
your heels would mean death).

| Roaming echo build | Before | After |
|---|---|---|
| Average heat | 0.00 | **0.21** (20% of frames hot) |
| Echoes in range | 0.0 | 0.3 |
| Echoes on screen | 5.0 | **7.1** |
| Kills/s | 1.2 | **3.1** |

A player touring their positions now keeps both the echoes alive and the barrel
hot.

> **Lesson (second time):** a measuring tool run with a policy that does not do
> the behaviour being measured can say nothing about that behaviour, but it
> **quietly prints a number.** A fixed echo-share constant in the Lion
> simulation, the pistol simulation's average, and the fleeing policy here are
> three faces of the same mistake.

**To check on a phone:** is heating at a position actually felt, or does the
heat gauge not read in a crowd? And is 0.21 average heat enough? If the rifle
build still feels weak while roaming, raise the heat rise rate (0.62).
