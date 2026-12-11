# Enemy roster

*Numbers and names as of version 1.3.*

The theme is **Greek myth**, with Typhon's brood as the spine — one pantheon,
one identity. Rule: **every enemy must ask a different question.** An enemy
that differs only in HP and speed is a recolour.

| Enemy | Opens | HP | Speed | XP | Behaviour | Question |
|---|---|---|---|---|---|---|
| Goblin | 0 s | 30 | 105 | 1 | Walks straight | The base threat |
| Harpy | 20 s | 18 | 168 | 2 | Fast zigzag | "Can you stand still?" |
| Eidolon | 42 s | 45 | 132 | 4 | **Hunts your echoes** | "Will you protect your past?" |
| Empusa | 65 s | 55 | 96 | 5 | **Leaves embers behind** | "Where can I stand in a moment?" |
| Minotaur | 85 s | 95 | 68 | 5 | Approaches, stops, charges | "Can you read your position?" |
| Kentauros | 95 s | 90 | 84 | 8 | **Hurls a rock at where you stand** | "Is standing still safe?" |
| Cerberus | 110 s | 80 | 118 | 6 | **Splits in two on death** | "Do you want to kill it *now*?" |
| Stymphalos | 118 s | 78 | 92 | 9 | **Stops in range and shoots** | "Is running always the answer?" |
| Gorgon | 138 s | 140 | 60 | 8 | **Slows you nearby** | "What do you do when you can't run?" |
| Telkhin | 150 s | 95 | 88 | 12 | **Armored; a detonated echo opens it** | "What opens the armor?" |
| Chimera | 165 s | 210 | 84 | 12 | **Ranged cone** (300 px, 50°) | "Can you get out of its way?" |
| Ker | 190 s | 65 | 155 | 7 | **Explodes on death** (105 px) | "Is killing it up close worth it?" |
| Lamia | 250 s | 120 | 105 | 11 | **Swells while standing by your echo** | "Is your echo worth protecting?" |
| Drakaina | 285 s | 190 | 62 | 16 | **Lays eggs on your echoes** | "Where your echo stands is no longer yours" |
| Amphisbaena | 300 s | 90 | 86 | 10 | **Two heads: spits where you are and where you're going** | "Is your path readable?" |

Plus **Cerberus Head** (24 HP), which only comes out of a dying Cerberus or a
Drakaina egg. Values are **starting** values and grow with the difficulty
multiplier. **140 s after a type opens its weight drops to 45%** — still
there, no longer dominant. All enemy definitions sit in one table; a new enemy
is one more entry.

**Each map has its own roster**: the map says who *can* appear, the opening
time says who is *ready*. Map 1: Goblin, Harpy, Eidolon, Empusa, Minotaur,
Kentauros, Cerberus, Gorgon, Chimera, Ker. Map 2: Harpy, Eidolon, Gorgon,
Cerberus, Ker, Lamia, Drakaina, Amphisbaena. Map 3: Harpy, Eidolon, Empusa,
Minotaur, Chimera, Ker, Stymphalos, Telkhin.

**Every roster rehearses its bosses.** Empusa and Kentauros teach "a circle on
the ground bursts" before Antaeus; Lamia and Drakaina teach "your echo can be
used against you" — and its answer, detonate — before Hydra and Echidna;
Telkhin teaches "a detonated echo opens armor" (35% passes, 5 s window, no
stacking) before Typhon. Before Telkhin, map 3's roster was all borrowed and
that sentence was first spoken in the middle of a boss fight.

Ker's blast went 155 → 105 px after phone play: at 155 you got hit from a
healthy-looking distance, so the punishment was luck, not decision.

## Knockback cuts the walk, it doesn't add to it

Knockback used to be added to the enemy's velocity, so net speed could go
**negative**. A knockback simulation found the fire rate that pins each type
in place: Gorgon 3.7, Minotaur 4.2, Goblin 7.4 shots/s — and **the player
starts at 4.5**. The slow, heavy part of the roster was pinned from the first
second and never asked its question. Now knockback **cuts** the walk
(`walk × (1 − knock ÷ full knockback)`, never below zero), a **per-type
knockback scale** runs from Goblin/Harpy 1.00 to Gorgon 0.25, and **bosses
are never pushed**. Hits with a push scale of 1.5 or more (Talos's Bronze
Ring, Aegis) still shove for real — there knockback *is* the mechanic.
→ [Knockback cuts the walk](../journal/2026-09-06-knockback-slows-walking.md)

## The shape of the threat must vary too

For a long time every enemy dealt damage the same way and the only answer was
*don't be there*.

**Chimera** used to walk straight and ask a stat question. Now it marks for
1.1 s and breathes a 300 px, 50° cone; stepping back isn't enough, you go
**around** it. The cone **locks at the mark**, or leaving range would be the
only escape. Contact damage 18 → 14.

**Empusa** leaves embers every 0.85 s (62 px, 4.5 s, 9 dps). Your echo walks
the path of ten seconds ago — if it burns, your recording walks you into it.
Embers outlive Empusa, like Cerberus's split. Range, radius and duration
**don't grow** with difficulty, only damage. They draw as soft purple-pink
rings with ember dots, not Antaeus's hard crater: cyan means "pick up", orange
is Antaeus's language.

**The shooters.** Phone play on 11 September: nothing on the roster ever
fired, and only boss fights made the player do more than run. Each map now has
one shooter with a different answer:

| Shooter | Map | Answer | Numbers |
|---|---|---|---|
| Stymphalos | Etna | **Go to it** — running doesn't help | range 560, windup 0.85 s, every 2.4 s, 380 px/s |
| Kentauros | 1 | **Move** — a rock lands where you stood | range 480, windup 0.9 s, flight 0.7 s, radius 70 |
| Amphisbaena | 2 | **Break sideways** — one head aims where you are, one where you're heading | range 520, windup 0.95 s, 540 px/s |

Weights are low (1.8–2.4): two shooters from two sides make "go to it"
impossible. Kentauros and Amphisbaena are capped at **three alive** — they
stood out of auto-aim's reach and piled up.

## Eidolon — the mechanic's guardian

It attacks your **echoes**, not you; near it an echo fades 3× faster. A purple
link line to its prey was removed — it cluttered the screen and pointed at the
wrong thing. The warning is on the echo: its life ring turns red and rewinds,
a bite ring flashes per drain tick, the echo trembles, and the HUD says
`⚠ DRAINING`. Saving the echo and abandoning it are both valid.

## Roster surge — familiar enemy, unfamiliar density

From **235 s** the spawn pool drops to **one type** for 20 s, then 70 s off. A
new type costs sprite, behaviour, balance and testing; a surge only changes
the **volume** of an existing question.

- **Familiarity threshold:** a type is a candidate only 30 s after it opens,
  so "what does this do" and "how do I handle a crowd of it" aren't asked at
  once.
- **Out:** Goblin (already most of the pool), Kentauros and Amphisbaena (their
  cap contradicts "all of one type").
- **Density scale:** Telkhin 0.3, Stymphalos 0.35, Chimera 0.4, Drakaina 0.45,
  Ker and Lamia 0.5, Gorgon 0.6 — stacked cones, blasts or slows are
  unreadable. The **tempo** rises instead (spawn interval × 0.65).
- **Never with a boss**, and a **3 s telegraph**: `HORDE INCOMING · Ker`.

A roster simulation: a 23 s Minotaur surge took its screen share from 4.8% to
13.9% — a surge forces only **new** spawns, so it feels longer than it is.

## Who gets culled

When the enemy cap is full, room is made for current types (at most 3 per
wave). "The farthest goes" targeted the special enemies: slow types enter the
screen last, so **58%** of spawns (Chimera 75%, Drakaina 84%) were deleted
unseen. Now **enemies the player has already seen go first**: 58% → 0%.
→ [Cull priority](../journal/2026-09-16-cull-priority.md)
