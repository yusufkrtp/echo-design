# Progression: levels, cards, families and companions

*Numbers and names as of version 1.3.*

Inside a run, power comes from cards picked on level-up. This document covers
how those cards are offered, how fast they can be taken, how rarity works, how
families branch a run, the duo cards, and the companions. Run-to-run
progression is in [08-meta-progression.md](08-meta-progression.md); the
Sphinx's fusions are in [07-limbo-and-sphinx.md](07-limbo-and-sphinx.md).

## Levels and upgrades

An enemy drops an **XP gem**; bigger values grow slightly and shift from blue
to gold. **A gem follows you wherever it is** (at full speed inside the 190 px
pickup radius). Gems used to wait where they fell, so kills your echoes made
**behind** you paid nothing. Levelling pauses the game and shows **4 offers**
(plus Curse's extra slot). Level cost grows as `previous × 1.20 + 3`.

**Magnet removed, gems shrunk.** Once gems followed you anywhere, pickup radius
only set how fast the last 130 px closed: invisible, not a decision. The magnet
card was deleted and the base pickup radius went from 130 to **190**. Gem
sizes shrank (0.85–2.10 to **0.55–0.95**): gem value is not a decision either.
See [Magnet removed](../journal/2026-09-05-magnet-removed.md).

**Four offers, not three.** You still take **one** card, so power and the level
curve do not change; you just see what you are looking for more often. Rarity
is rolled per card, so the rarity constants were scaled by **0.79** (derived
from `1 − (1 − p)^n`) to keep the per-screen chance the same. Otherwise the
fourth slot would have been a silent power raise. An offer simulation measured
it, and the smoke check guards it.

### Cap: saturated options leave the pool

Players said "after a point my picks do nothing", and they were right: some
upgrades **saturate**. Long Barrel stops mattering once bullets leave the
screen; Long Echo once it only makes echoes older. They **ate an offer every
level**. The harm was not a weak card, it was *fewer chances to see a good
one*. Saturated cards now leave the pool, and the button shows `2/4`. Only the
flat scalers are unlimited: **Sharp Tip, Sturdy Body, Curse.**

**The cap came down to 4.**

> Playtest note: "One echo buff (cap 8) is eight of the same card, I don't bother."

Compensating ("bigger per level, same total") pushed the power ratio from 15.2
to 22.2 and was reverted. The number of **levels**, not the level cap, limits
how many cards you take, so a smaller cap redirects picks elsewhere by itself.
See [The cap came down to 4](../journal/2026-09-08-cap-down-to-4.md).

### Time gate

A power-growth simulation showed an all-damage build's DPS growing **3254×**
over 300 s while enemy health grew 11×; Antaeus died in 1.2 s. The level cap
asked "how many times" when the problem was "**when**"
([decision 0003](../decisions/0003-upgrade-cap-tied-to-time.md)). The cap at
time t is `free levels + t / interval`, combined with the level cap (whichever
is smaller).

| Upgrade | Gate | At 60 s | At 180 s |
|---|---|---|---|
| Sharp Tip | 2 + t/55 | 3 | 5 |
| Quick Trigger | 1 + t/70 | 1 | 3 |
| Heavy Pistol damage / rate | 1 + t/42, 1 + t/44 | 2 | 4 (level cap) |
| Family damage cards | 1 + t/65 | 1 | 3 |
| Warming Barrel | 0 + t/65 | 0 | 2 |
| Curse | 0 + t/180 | 0 | 1 |

Warming Barrel's first level is not free: it is the only exponential card.
**The gate applies to rarity too** (a rare offer needs room under the time
cap). A gated card **does not appear at all**; shown but unpickable reads as
broken. See [Time gate](../journal/2026-09-06-time-gate.md).

**Damage +25% became +20%.** The complaint ("way too much damage") was right,
but the cause was the missing gate. **The gate came first, then the multiplier
was re-measured.** The first guess was "with the gate it no longer matters",
and the measurement disagreed: the multiplier is exponential, the gate only
limits the count. **1.20** is mid-target and still the strongest card. See
[+25% damage](../journal/2026-09-06-25-percent-damage.md).

**The echo did not get weaker, the gun got bigger.** The aim fix
([decision 0001](../decisions/0001-echo-aims-with-a-cone-tolerance.md)) raised
the echo's hit rate from 17% to 53%, and "the echo feels weak" did not change.
The echo takes a **snapshot** of the gun at birth, and before the gate the
player grew 3.5× in 40 s. After the gate, the echo's damage share at 30 / 90 /
240 s was 54% / 50% / 57%, and the aim cone was left alone. See
[The echo did not get weaker](../journal/2026-09-06-echo-did-not-get-weaker.md).

### Rarity: the second half of the same argument

Some cards **never saturate but are always dull** (Sturdy Body, Featherfoot),
with the same harm. **Rarity belongs to the size of the offer, not the card.**

| | Sharp Tip | Sturdy Body |
|---|---|---|
| Common | Damage +20% | Max HP +25 |
| ◆ Rare | Damage +44% | Max HP +50 |
| ★ Legendary | Damage +73% | Max HP +75 |

Classic rarity would make you see damage *less*. Here a gold "+75 HP" can beat
a common "+20% damage", and the thrill becomes **"a rare Sharp Tip appeared"**.
Rarity **applies the card several times** instead of using a multiplier: a
Legendary is the card three times, three levels off the cap. No curve needs
recomputing and caps hold; what a Legendary gives is **choice**, three levels
to spend elsewhere. So **every single-level card is always common**, and a card
at 3/4 can be Rare at most.

| Per card, at player level | Common | ◆ Rare | ★ Legendary |
|---|---|---|---|
| 1 | ~84% | ~14% | ~2% |
| 20 | ~57% | ~32% | ~11% |

The late pool goes stale, so the screen needs noise exactly there. **At most
one Legendary per screen** (two gold cards just shine), and a **bad-luck
streak** rule: after three all-common screens a Rare is guaranteed. A system
you never feel does not exist.

**Colours:** white = ordinary; ◆ blue = Rare; ★ gold = *"this run is different
from now on"*, either a family opener (a "new path" ribbon) or a Legendary;
red = Curse. Opener and Legendary share gold on purpose: gold means "what
follows changed", not "strong". Curse stays red whatever its rarity: "risky"
beats "big".

**The card carries the rarity.**

> Playtest note (phone): "Even when a Legendary comes I don't get that feeling."

The system worked but **was not on screen**. Rarity only tinted the label, and
after the 400 ms input guard the eye reads **shape** first. Cards now wear
textured frames in three silhouettes: plain plaque (common), carved plaque
(rare and Curse), thick gold meander (opener, Legendary). Only a **Legendary**
gets an outer halo, a thin gold line 3 px outside the card, pulsing in
counter-phase. That finally splits gold's two meanings: same **colour**,
different **shape**. The halo ignores taps (decoration that eats taps reads as
"the card can't be pressed"), and the smoke check tests it. The ribbon sits on
top (`◆ RARE · two levels at once`); the entry bounce plays once, and only a
Legendary pulses. See [The shape channel](../journal/2026-09-07-card-shape-channel.md).

**The number on the card is that offer's real number.** A Legendary card once
said `Damage +25%` and left the cubing to you. Card text is now computed from
the same constants as the effect, for the number of levels the offer gives; the
smoke check requires every multi-level card's text to change at Legendary.

**Ribbons:** an opener gets a gold "new path · opens its own upgrades" ribbon;
a fork gets `CROSSROADS` (neutral, it opens nothing); ordinary cards get none.
Every card that locks a group shows "closes the other barrels". A player who
saw two shotguns in a row concluded "this game has no other guns". **An
irreversible cost must be visible before the tap.**

**A Legendary is heard.** Its sound rides **on top of** the C-E-G level-up
fanfare, the same chord an octave up and faster: an *overflow*, not a second
fanfare.

**Weight** is a separate question: rarity is "how big", weight is "how often"
(the same pattern the enemy roster uses). Sharp Tip 1.4, Quick Trigger 1.3,
openers 1.25, Piercing Tip 1.2, most cards 1.0, Curse 0.8, Ambrosia / Long
Barrel / Greed 0.7, Featherfoot 0.6, Sturdy Body 0.55. Flat stats stay (rarity
can make them valuable); they just need not show up every level.

## Families

Most families have an **opener**. Until it is taken, the family's cards do not
appear, so the screen never shows "four useless options" and runs branch
differently.

**Base** (always open): Sharp Tip, Quick Trigger, Long Barrel, Piercing Tip,
Featherfoot, Sturdy Body, Ambrosia, Greed, Curse.

### The barrel group: one weapon per run

Seven weapon openers lock each other out. **Every weapon sells something
different and asks a different question** about the relation between player
and enemy.

| Weapon | Axis | Question | Trade |
|---|---|---|---|
| Heavy Pistol | Weight | — | ×1.9 damage, ×0.38 fire rate, +1 pierce; opens the Second Pistol branch |
| Buckshot | Range | "Where are you standing?" | 3 pellets × 0.60; 1.8× only if all hit |
| Burst Fire | Time | "Will the enemy still be there?" | 3 rounds × 0.55, full range, symmetric spread |
| Assault Rifle | Stillness | "Can you stand still?" | ×2.2 rate × 0.48 damage (1.06× cold); heat doubles damage |
| Lightning | Density | "Are you gathering the crowd?" | Strikes the nearest enemy from the sky, then hops on to 3 more (max 10 hops); weak on one target; echoes call their own strikes and can conduct |
| Scythe | Distance | "Can you get close to them?" | Reaps a wide, short arc along the aim; heavy, slow, knocks the crowd back; rewards closing in |
| Laser | Line | "Which way do you bend the line?" | A flat-damage beam that hits 3; branches into Binding Beam (slows what it touches) or Needle Beam (stops at one target, hits far harder) |

**Heat depends on movement, not firing** (standing: +0.62/s, full in 1.6 s;
walking: −0.80/s). Tied to firing, auto-aim kept heat at 1.0: a disguised
multiplier. **Firing is not a decision in this game; moving is the most
expensive one.** A heat simulation measured constant running at 1.07×,
run-stop-run 1.30×, holding position 1.86×, rooting 1.98×. The spread is the
mechanic, and it points the same way as every other pressure in the game
(stand by your echo, feed Ixion's Wheel, use the Styx Ring). The forks go
opposite ways: Heavy Barrel *softens* the cost, Red-Hot Barrel raises reward
*and* cost. Heat shows on the rifle itself, not on a bar. **Each echo has its
own heat**: record ten seconds of holding a corner and that echo fires a hot
barrel.

Burst Fire feeds Quick Trigger instead of fighting it (the burst compresses to
fit the trigger interval). An earlier sweep weapon was removed: spreading was
already the shotgun's job, and with auto-aim the player cannot steer a sweep.

The three bulletless weapons (Lightning, Scythe, Laser) take damage from the
same source as bullets (`bullet damage × pellet scale × power`), so Sharp Tip,
echo power and Mneme all apply. Piercing Tip adds one target only on the
Laser: it is dead on the Scythe, which hits everything in its arc, and on
Lightning, where it duplicated Forked Tongue.

**Scythe retune** (3 Oct 2026).

> Playtest note (phone): "It should one-shot a Harpy."

7× damage per sweep (84), 0.14× fire rate, no target cap (everything in the
arc is hit), arc ceiling 170°, reach ceiling ×1.25 (227 px). A plain Harpy (18
× difficulty = 50 at 3:00, 83 at 6:00) dies in one sweep. A weapon simulation
(240 s, 60 s warm-up, 2 runs) put the Scythe at 7.2 / 13.7 / 12.5 kills/s
(roaming / still / diving) against the other seven weapons' medians of 8.5 /
13.2 / 11.6 (0.85× / 1.04× / 1.08×). A fully built Lightning (10 hops) is 1.9×
the opener-only bolt in a dense 16-target swarm (static test: 4.2× basic
against 2.2×) and unchanged on a single target (0.79×); its real-run numbers
swing too much to call a band.

**Second Pistol** exists only after Heavy Pistol, fires backwards, and deals
`bullet damage × 0.55`. Two equal heavy pistols would not be a trade.

### Ixion's Wheel

Two discs orbit you and hit only what is **close**: the first card that says
"stand in the crowd and dance", a direct answer to endless running. Not a
"shuriken" (one pantheon): Ixion was bound to an ever-turning wheel of fire,
endless repetition, a relative of the echo mechanic.

### Echo family

Strong Echo, Long Echo, Frequent Echo, Many Echoes, and **Styx Ring** (opener:
a damaging ring around every echo) with Rising River and Raging Waters. A card
that added 3 s of recording was removed: the recording loops, so a longer
recording only drew the same route wider, an empty card diluting the real
ones. **The Styx Ring is the first real answer to the Eidolon**: echoes stop
being bait and become a **position**
([decision 0002](../decisions/0002-the-echo-is-a-position.md)); the ring fades
with the echo's power.

**Detonate Echo's own branch.** Every echo card grew the same verb ("a better
position"), while detonating, the core of map 3, had nothing to build on.
**Broken Mirror** (+30% harder) and **Scattered Voice** (+25% radius) ask
opposite questions: spend a few well, or many at once. Neither needs an
opener; the button is in your hand from second one. **Warm Trail** stretches
the visit reward (5.0 to 12.3 s): every other echo card pushed you to *stay*;
this one rewards the lap, by duration rather than a bigger buff.

### Curse: handing difficulty to the player

A fixed curve gets easier for a good player; with Curse **you** raise the
difficulty when you feel strong. It balances itself: the multiplier grows enemy
health **and** XP, so the risk-taker levels faster. **Never before 180 s**: "am
I strong enough?" is always "no" in the first three minutes, and an early Curse
was a red card eating an offer. **Unlimited, but not on every screen**: capping
it at 1 killed the idea, and a guaranteed free card became a button. It sits in
its **own extra slot**, appears with a 45% chance, one level per 180 s. HUD:
`Curse: 3`.

### Duo cards

Hades-style duo cards
([decision 0011](../decisions/0011-fusion-cards-in-the-shop.md)): when two
parents are both at level 2, a third, single-level card can enter the pool; the
parents stay. A duo fills the **gap** between its parents. Sharp Tip + Piercing
Tip giving more damage would just be another Sharp Tip level; the duo turns
piercing into damage, a reason to keep both. Level-up only, by chance only,
never on the boss screen. Eight duos (Rift, Titan Blood, Echo Trigger, Four
Barrels, Wind Trail, Shattered Shot, Ember Vigil, Echo Wheel): three are free,
five are bought in the shop. **Purple**, so rarity, risk and duo never share a
channel.

A duo is not a **fusion**: a fusion only comes from the Sphinx in limbo and
seals its two inputs (see [07-limbo-and-sphinx.md](07-limbo-and-sphinx.md)).

More than half of the pool is echo-specific or touches the echo. An echo
snapshots your gun at birth, so take the shotgun later and your *new* echoes
fire pellets while the old ones keep their old gun.

## Companion: the upgrade that grows before it works

Everything else works immediately; the companion does not. You pick **one** of
three (the others lock) and it follows you as an **egg**: *stronger now, or
later?* A plain timer was the first design, and it was wrong: waiting is not a
decision. The egg grows **with your echoes** (within 260 px). That ties it to
the signature mechanic, adds to "stand by your echo", and **makes the Eidolon
the companion's enemy** without a single extra rule. The egg never **dies**:
what you paid a level for can be delayed, not taken.

| Food source | Per second |
|---|---|
| Base (no echoes) | 0.55 |
| Each echo in range (max 4) | 0.45 |
| Each Curse level | 0.12 |

Hatching needs 100: ~55 s fed by three echoes, ~103 s with one, ~180 s
ignoring the mechanic. **Curse feeds it** on purpose: pay for waiting with risk,
not only time. **Quick Hatch** (+45% growth) lets you pay a second level
instead. **Window 60–480 s**: too early you burn a level with no echoes to feed
it; too late it cannot mature. **At most one companion opener per screen**;
forks are exempt, because seeing both side by side *is* the decision.

### Three companions

Each has an opener, two locking forks going **opposite** ways, and two flat
scalers.

**Amalthea** (the goat who nursed Zeus): a **shield** that refills every 10 s
and absorbs one hit **completely**. Late-game hits reach 100+, and "30%
blocked" means nothing on screen, while *"this hit didn't land"* reads in one
frame. **Aegis** rewards being hit (the shield bursts and shoves); **Nectar**
rewards not being hit (refills flow into HP).

**Talos** (Crete's bronze giant) **goes to the fight**: it drifts toward the
nearest enemy (at most 300 px from you) and throws spears; where it goes shows
the threat. **Bronze Spear**: rarer throws, 2.4× heavier, pierces 2, *that one
thing*. **Bronze Ring**: two plates shove what they touch, making room rather
than killing; unlike Ixion's Wheel it goes *into* the crowd.

**Mneme** (a Muse; "memory") boosts **shots** within 230 px, +12% before a path
is chosen. **Your Own Voice**: she stays with you, your shots +35%. **The
Echo's Voice**: she goes to the nearest echo, echoes +60%. The fork puts the
game's central question on one card: strengthen yourself, or strengthen your
echoes. The Echo's Voice is bigger because echoes are born at 45% power and
fade, and Mneme leaves your side; it also reaches the Styx Ring. See
[Mneme measured, and left alone](../journal/2026-09-10-mneme-measured.md).

**Visibility:** the companion carries **the echoes' ring**, this time filling
up; the HUD shows `Talos egg 62%`; there is no feeding line (the Eidolon
lesson); a hatch sound plays once per run. **Its power derives from yours**
(Talos deals 85% of your bullet damage), like the echo's power ratio, or it
would vanish late in a run.

**The fork gets its own screen.** In the pool, the most character-defining
choice competed with "Damage +20%" and could stay hidden forever. Now the hatch
opens a dedicated screen with both paths. The pick is recorded as a path, not a
level; otherwise the run would count it as a level-up and silently consume one.
See [The fork gets its own screen](../journal/2026-09-07-fork-gets-its-own-screen.md).
