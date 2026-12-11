# Limbo and the Sphinx

*Numbers and names as of version 1.3.*

Limbo is a calm stop between maps. After the gate boss of map 1 (the Nemean
Lion) and of map 2 (Echidna), the field goes quiet under a grey mist. The Sphinx
sits there and asks one riddle. Beside her is Charon's altar, a small shop that
takes obols. On the right is a door, and walking through it is the only way on.
First playable in October 2026.

## Flow

```
gate boss dies ── boss reward (+ any level-ups) ── LIMBO ── door ── veil + map name ── gate choice
                  (same map, same arena)             │
                                                     └ riddle (once), altar (any time), door (any time)
```

- **The reward comes first.** The shop and the fusion picker should see the
  full build, and a reward screen opened on top of limbo would hide the
  answer circles. Limbo opens only once no reward or level-up is pending.
- **Limbo comes before the veil, not after the gate.** The old riddle gate sat
  after the gate choice and squeezed a riddle into the map transition. Limbo
  closes the map that just ended. The veil, the new map's name and the gate
  then open the next one, exactly as before limbo existed.
- **Outside time.** While limbo is open the run clock stops (no difficulty
  growth), and so do spawns, the boss clock, echo births, the urn spawner and
  saving. The echo trail and the surge line are hidden.
- **Arrival.** A short fade covers the move: limbo is laid out around a centre
  that fits the arena, and the player is placed in front of the Sphinx. The
  camera leans up toward her (the same lean Typhon's fight uses) so her wings
  clear the HUD's top row and the player stays above the speech box.
- **The door.** Standing in its circle for 0.8 s leaves. Leaving without
  answering counts as abstaining. The visit is written to the run log, and the
  transition to the next map starts.

## Riddle

Three circles, three answers written inside them (with an enemy silhouette
when the answer is a roster type). **Standing 1.4 s on a circle locks the
answer**; stepping off undoes it. There is no countdown. The old riddle had a
4 s window because it was asked between fights, but limbo is outside time, and
a timer would only hurry the one decision here that cannot be taken back. Only
the player answers, not the echo: the riddle is put to Narcissus, and the echo
stands still in limbo.

| Where | Result |
|---|---|
| Right circle | **Fusion** (below). No fusable pair: 4 obols instead. |
| Wrong circle | The Sphinx **devours** one level of a random card. |
| No circle (walk out) | Nothing. Only the one who bets pays (the old riddle's rule). The Sphinx has the last word: one of four short lines, held 1.6 s before the veil. |

**Music.** Limbo has its own calm track, the only one in the game (see
[10-audio-direction.md](10-audio-direction.md)). Leaving needs no restore: the
transition's veil stops the music and the next map starts its playlist.

**Pools.** Each limbo has its own pool of 26 riddles; one is picked per visit,
and the right answer's circle is random. No riddle repeats until its pool is
used up, and a new round never opens with the riddle just asked.

## Fusion

A right answer lets the player pick two cards they own. The two fuse into one
card that can be had nowhere else.

- **Inputs are sealed, not lost.** Their levels keep working exactly as before
  (no stat is taken back). They stop existing as separate cards: never offered
  again, never sold, never devoured.
- **The fused card adds what the two could never give:** a **small new
  mechanic**, plus a smaller stat step past their caps and a bonus per input
  level.

  > Playtest note (4 October): "stronger, and different".

- **Fused level = level A + level B**, shown on the card (`FUSION · Lv5`). The
  per-level bonus stops at a fused level of 10, because Sharp Tip and Sturdy
  Body have no cap.
- **Why stronger than the sum but not broken:** you keep the sum, you gain a
  rule no card has, and the stat step was cut to make room for it (e.g. Hand
  of Achilles ×1.20 to ×1.10 fire rate, Geryon's Buckshot +2 to +1 pellet).
  The price is the seal: both inputs stop growing. On two maxed cards the seal
  is free (the reward for building deep). On Sharp Tip it is a real decision.
- **Not a duo.** A duo (purple) is a pool card whose parents stay. A fusion
  (moss green) only comes from the Sphinx and seals its inputs. If both exist
  (Rift and Piercing Fury), the larger pierce ramp wins; they do not stack.
- **Order.** The fusion enters the card log after every input level, and its
  effect reads the inputs' levels when it runs. A save replay or a rebuild
  therefore gives the same numbers.

### The sixteen fusions

Mechanic damage is **echo damage** (teal numbers, counted in the echo's damage
share): "an echo of the shot" is the theme.

| Fusion | Inputs | New mechanic | Mechanic numbers | Stat step (+ per fused level) |
|---|---|---|---|---|
| Piercing Fury | Sharp Tip + Piercing Tip | a bullet that pierces an enemy leaves an echo burst | r 56, 35% of the bullet, ≤14/s | +1 pierce, pierce ramp 5%/lv (30–40%) |
| Hand of Achilles | Sharp Tip + Quick Trigger | every 6th trigger pull is fired again by an echo, 0.18 s later (any weapon, teal) | 60% power | fire rate ×1.10, damage +2%/lv |
| Bow of Artemis | Quick Trigger + Long Barrel | a bullet that reaches the end of its range bursts in silver | r 60, 40% of the bullet, ≤10/s | range ×1.25, fire rate +2%/lv |
| Prometheus | Sturdy Body + Ambrosia | healing past full fills a shield | 20 overheal = 1 charge, holds max(1, Amalthea slots) | +0.2 regen/s/lv, +4 max health/lv |
| Hermes | Featherfoot + Warm Trail | running leaves burning echo footprints | one per 70 px, 1.6 s, r 50, 35% of bullet damage every 0.25 s, ≤10 alive | speed ×1.08, echo visit +6%/lv |
| Splitting Echo | Many Echoes + Long Echo | an echo whose life runs out splits once into a weaker self | 35% of its life again, half power (violet flash) | +1 echo, echo life +1.5 s/lv |
| Clear Voice | Strong Echo + Frequent Echo | every newborn echo releases a shockwave | r 140, 120% of bullet damage | echo interval ×0.92, power +2%/lv |
| Broken Sky | Broken Mirror + Scattered Voice | a detonated echo rains shards around it | 3 × r 70 at 110 px, 35% of the blast, 0.35 s later | blast ×(1 + 5%/lv), radius ×1.08 |
| Styx Flood | Rising River + Raging Waters | an enemy dying inside a Styx Ring sends a ripple | r 100, 3 s of ring damage, ≤8/s | ring damage +5%/lv, radius ×1.10 |
| Geryon's Buckshot | Extra Pellets + Heavy Shot | a pellet that kills ricochets once to the nearest enemy | 260 px, 60% (an echo pellet: never bounces twice), ≤12/s | +1 pellet, pellet damage +2%/lv |
| Amazon Volley | Extended Mag + Strong Powder | an echo bullet follows each burst down the line | 120% of one bullet, pierces 4 | +1 burst bullet, damage +2%/lv |
| Hephaestus | Full Chamber + Hair Trigger | a pistol kill sprays molten slag | r 70, 50% of the shot, ≤8/s | fire rate ×1.08, damage +2%/lv |
| Chain of Zeus | Forked Tongue + Charged Cloud | a thunder echo strikes the same spot 0.5 s after every bolt | ring 64, 60% | +1 chain jump, damage +2%/lv |
| Sickle of Kronos | Wide Sweep + Whetted Edge | every swing is repeated by a ghost swing (teal arc) 0.3 s later | 45% | arc +10°, damage +2%/lv |
| Ray of Helios | Pure Crystal + Long Barrel | an enemy killed by the beam flares | r 80, 4 beam ticks, ≤8/s | beam +3%/lv, range ×1.10 |
| Fire of Ixion | More Wheels + Heavy Disc | discs set what they touch ablaze | 3 s at 25% of disc damage/s, ≤24 burning | +1 disc, disc damage +3%/lv |

**Performance.** All sixteen run through one shared effect system. Wherever
the triggering event happens (a bullet hit, pierce or expiry, a bulletless
strike kill, a trigger pull, a bolt, a swing, an echo's birth, detonation or end
of life, an enemy death, overheal, a disc hit), the game checks one flag before
calling in, so a run without fusions pays one boolean per event. Events raised
inside the bullet system's hit loop are **queued** and handled on the next
physics step, because a burst queries the same target list the loop is walking.
Fixed sizes everywhere: a 64-event queue, 48 rings, 10 footprints, 24 burning
enemies; a full list drops the new event. Per-hit triggers have a per-second
cap (table). Rings are drawn by that single system, with no new objects per
effect, and the visuals reuse existing effects (the bolt and scythe trails in
echo colour, the shared burst effect for the rare big ones). Colours: teal for
echo repeats, silver (Artemis), gold (Helios, Prometheus), orange (Hephaestus,
Ixion), violet (Splitting Echo), blue (Styx Flood, Broken Sky).

### Power

A fusion simulation: a controlled crowd (28 standing Goblins, replaced when
killed), the player circling, echoes detonated every 10 s, 40 s per run, the
same seed with and without the fusion (inputs at level 3, run clock at 300 s).
Damage per second, with fusion divided by without. Run-to-run noise is about
±15% (Prometheus has no damage mechanic and still moved to 0.86):

| Fusion | DPS × | Fusion | DPS × |
|---|---|---|---|
| Piercing Fury | 1.20 | Styx Flood (3 s ripple) | 1.12 |
| Hand of Achilles | 1.78 | Geryon's Buckshot | 1.53 |
| Bow of Artemis | 1.13 | Amazon Volley | 1.15 |
| Prometheus | 0.86 (defensive) | Hephaestus | 1.28 |
| Hermes (r 50, 35%) | 1.05 | Chain of Zeus (60%) | 1.34 |
| Splitting Echo | 1.00 (no echo outlives 40 s here) | Sickle of Kronos | 1.35 |
| Clear Voice | 1.29 | Ray of Helios | 1.70 |
| Broken Sky | 1.05 | Fire of Ixion | 1.31 |

The simulation cannot show Hermes (standing Goblins never walk over the
footprints), Splitting Echo (no echo reaches the end of its life in 40 s) or
Prometheus (defence). Hermes, Styx Flood and Chain of Zeus were raised once
after the first pass (they measured at or under 1.0). Nothing is above ×1.8:
exciting, not run-breaking, to be checked on the phone.

**Picker.** It offers only pairs the player owns: both levels above 0, neither
sealed, the fusion not yet made, and alive for the weapon in hand (the same
"dead card" rule as the level-up pool). `DECLINE` is allowed. **Fallback**: with
no fusable pair, the Sphinx pays 4 obols. A solved riddle should still buy
something, and coin spent right there at the altar is the one reward that fits
any build.

**Where it shows:** the fused card (green stone plaque, `FUSION · Lv5 ·`
inputs), the HUD's fusion line under the left column (kept for the rest of the
run, like Curse), the playtest log line (fusions made, with inputs, levels, map
and second), the `RECENT RUNS` screen, and the card log.

## Shop (Charon's altar)

Standing on the altar opens it (the game pauses, like every choice screen).

| Rule | Number | Why |
|---|---|---|
| Gate boss bounty | 3 obols (Nemean Lion, Echidna) | enough for one common card without selling |
| Sell, per level | 1 obol | rarity belongs to the offer, not the card: a Legendary pick already sells as three levels |
| Sell, single-level non-opener card | 2 obols | its one level is the whole card |
| Sell cap | 2 levels per limbo | limbo stays a short stop; selling the whole build is not a plan |
| Offers | 3, one of them Rare (two levels) when it has the room | one real choice per visit |
| Buy | common 3, Rare 5 | 1:3 sell:buy, so selling is a re-shape, never a profit |
| Reroll | 1 obol, once per limbo | |
| Carry | unspent obols carry to the second limbo, are gone at run end, and are kept in the mid-run save | |

Offers follow the level screen's pool rules (caps, time gate, families, dead
cards), minus forks, companions, duos and Curse: limbo is a trade, not a second
level screen. **Not sellable:** family openers and weapons (selling one would
orphan a family), fork and lock cards (a decision, not a level), the companion
family (its state lives in the companion itself), Curse (selling difficulty
would be a free exit), duos, fusions and sealed cards. The same list decides
what the Sphinx can devour.

Removing a level cannot "un-apply" a card: cards multiply and add, and those
operations do not commute. So the player is reset to a snapshot taken before
the first card, and the card log is replayed without that level. This is the
same replay the mid-run save uses on restore, so a rebuilt player and a
restored one cannot differ; a check compares them.

## Devour (wrong answer)

- One level of a random card from the removable list (above), never a fusion
  and never a sealed input: the fusion is her gift, and she does not take it
  back.
- If nothing is removable she takes 2 obols; if there are none, nothing.
- Feedback: the card appears low centre in loss red (`Lv2 → Lv1`, `DEVOURED`),
  holds for about a second, then flies into the Sphinx's head, shrinking and
  fading. She flashes red, with the shield-break sound.

## Save and continue

Limbo is a **blocked moment** for the mid-run save ("You can save once you
leave Limbo"). Quitting mid-limbo loses only the limbo visit: the last save on
disk is from before it, and loading it never reopens a half-done limbo. Obols
and fusions are part of the save.
