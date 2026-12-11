# Test bot

*Weapon and card names as of version 1.3. Results are dated in the text (11-13 October 2026, before version 1.1) and were not re-measured for 1.3.*

A bot that plays whole runs headless, the way a player would, and reports
what broke. It exists because the run cannot be play-tested by hand after
every change, and the smoke check and the simulations only test pieces:
nothing walked the real run through card screens, gates, boss entrances,
limbo and map transitions.

It is a **run-through smoke tool**, not a test suite
([decision 0007](../decisions/0007-smoke-check-instead-of-a-test-suite.md)
still holds). Nothing asserts; it plays and writes down what happened.

Headless at a fixed 60 fps, a run plays at ~15-20× real time: a full run to
Typhon (~12 min of run clock) takes under a minute. Each run gets a seed,
so the same seeds can be replayed before and after a change.

Weapon names below are the shipped names. The Pistol is the default
starting weapon; the Heavy Pistol is the bought one.

## How it plays

**Same inputs as a thumb.** It writes the same joystick and aim inputs a
thumb would and presses the HUD's detonate button. It never moves the
player, heals it or touches a timer. Screens are answered through their own
buttons after a short think delay. The 400 ms input guard is bypassed
because it is real-time and the bot runs faster than real time.

**Movement.** At every decision interval it scores 16 directions plus
standing still. A direction's cost is the danger along the straight path
the player would walk in the next second, plus small wants: weapon distance
from the focus (boss first), XP gems, echo visits, staying off the arena
edge, and not zigzagging. Every threat is turned into one of three shapes:

| Shape | Sources |
|---|---|
| mover (circle on a line; exact closest approach) | enemy bodies, enemy shots, ground hazards in their window (warning included), a charger's dash, rocks in flight, Typhon chunks, Antaeus's leap landing, exploders (radius = blast) |
| capsule (segment in a time window) | a charger's path during windup, Typhon serpents |
| cone (sector in a time window) | Chimera breath, the Lion's swipe |

**Boss playbooks** carry what the generic danger field cannot: a boss's own
move geometry and its weak point, played like the "clever" player of that
boss's simulation. A playbook can add threats, add a cost for odd shapes (a
ring with a gap, a ram column), set a goal spot (bait a pounce into a
pillar, step into a bolt ring, carry the stake round his back), hold the
aim and ask for a weak-point detonation. It also counts what the GAME did
at the weak point (staggers, cauterised stumps, cancelled births,
blindings, armour windows) for the report, so a broken mechanic shows up as
a zero.

**Detonation.** Never a fresh echo (<6 s), at most every 4 s. Reasons: an
egg in a blast radius, the boss inside one (with old echoes or a full cap),
Typhon's armor, a crowd, low health in a crowd, a full cap about to fade.

**Limbo.** Answers the riddle correctly with the profile's chance (10%
abstain), visits the altar if it can afford a card, buys what it can,
leaves by the door.

### Boss focus and the careless arm

A **focus** run makes the player unhurtable until one chosen boss's fight
(a grace timer, refreshed every frame), so every run reaches that boss with
a build earned by playing, fights it for real, and ends when it dies. The
same seeds are then played again with the playbooks switched off. The pair
measures one of the [boss design rules](../design/04-bosses.md) in the real
game: using the weak point should pay loudly, ignoring it should be slow but
never a wall.

### Wrath and seals

Nemesis's Wrath on maps 2 and 3 can be set per run (one level for both, or
one per map), and a run can be told to equip no seal and no keepsake. Both
change memory only, before the run is built, and the report carries the
levels used. The [meta-progression](../design/08-meta-progression.md)
calibration compares where runs die with no seals and full Wrath against no
seals and no Wrath.

### Boss baseline and the playbook A/B

Baseline (11 Oct 2026, medium skill, natural builds, no playbooks, 4 seeds
each): every boss died in 20-50 s on average (Polyphemus 20, Hydra 27,
Echidna 31, Nemean 31-39, Antaeus 44, Typhon 49) with little damage taken;
the hurting moves were Hydra's fume, Echidna's embrace / erupt / shadow,
Polyphemus's rams, Typhon's roar. Fixed boss health plus a run-earned build
races the weak points, the same picture as the phone log described in
[the bosses doc](../design/04-bosses.md).

A/B with the playbooks (12 Oct 2026, medium skill, builder card policy,
seeds 1-6, A = playbook, B = no playbook; damage is the average taken in
that boss's fight):

| Boss | Fight (A / B) | Damage (A / B) | Deaths (A / B) | Weak point counters (A, 6 runs) |
|---|---|---|---|---|
| Nemean Lion | 29 / 56 s | 48 / 35 | 2 / 1 | 24 staggers from 24 pillar crashes, grip 20 s |
| Hydra | 23 / 24 s | 20 / 47 | 0 / 1 | 15 stumps cauterised, 3 regrown |
| Echidna | 22 / 22 s | 7 / 86 | 0 / 1 | 9 of 10 births cancelled, 9 of 9 coils escaped |
| Polyphemus | 22 / 16 s | 0 / 48 | 0 / 1 | stake taken 7, blinded 4, crashes 2 |
| Typhon | 32 / 28 s | 13 / 3 | 0 / 0 | 71 armour windows hit, shelter 0 |

Every weak point fires in the real game; the playbook arm takes far less
damage on Hydra, Echidna and Polyphemus. Nemean's and Typhon's extra damage
comes from one seed each (seed 6, the long run): the Lion's dive caught the
bot cornered twice, and Typhon's roar hit it standing on its shelter spot,
and the shelter counter stayed at 0 in all six runs, so the Typhon shelter
goal does not work yet. With natural builds the fights stay a DPS race
(16-32 s): using the weak point pays in health, not yet in time, except on
the Lion.

Found while measuring:

- The boss reward offers Silence. Taking it stops echo births for the rest
  of the run, so no detonation weak point (Hydra's stumps, Echidna's
  births, Typhon's windows) can fire again. The builder card policy skips it
  now; the random policy still takes it.
- Nemean seed 2: the player dies in the first 1-2 s of the Lion fight to the
  entrance crowd (Ker blast, Chimera breath), before the Lion has done
  anything.
- Antaeus has no playbook and drags on some seeds (307 s at worst, flagged
  as long fights).

## Weapon balance

Two arms per weapon, same seeds, builder card policy (which follows the
weapon's card family):

- **Offense arm**: the player cannot be hurt at all, so every run plays to
  Typhon. Boss health is fixed, so the fight times are the weapon's offense
  with the build it earned. Also the game's own DPS meter at each boss
  spawn, kills per minute, and damage dealt split by source.
- **Survival arm**: a normal run. Win rate, death minute, map reached,
  damage taken per minute: how far the weapon carries a player who has to
  dodge.

Damage dealt by source comes from a listener on the game's damage meter:
the bot labels every hit with what caused it, and whether an echo fired it.
The amount is the meter's: before armour and weak-point multipliers, capped
at the health left. The summary groups it into the weapon itself, echo
shots, detonations and other (pets, orbiters, auras).

### First pass

First weapon pass (12 Oct 2026, medium skill, seeds 1-5, 80 runs, no
errors):

| Weapon | Boss fights, offense arm (Ant / Nem / Hyd / Ech / Pol / Typ, avg s) | Sum | DPS at Typhon | Normal runs won |
|---|---|---|---|---|
| Buckshot | 33 / 20 / 12 / 9 / 7 / 7 | **87** | 14406 | 1/5 |
| Burst Fire | 42 / 33 / 17 / 11 / 8 / 7 | 118 | 11259 | 1/5 |
| Laser | 29 / 27 / 22 / 18 / 20 / 23 | 139 | 9674 | 2/5 |
| Pistol (default) | 43 / 27 / 23 / 22 / 21 / 29 | 165 | 10312 | 1/5 |
| Heavy Pistol | 62 / 42 / 22 / 12 / 14 / 18 | 170 | 11305 | 0/5 |
| Lightning | 43 / 38 / 20 / 26 / 27 / 61 | 215 | 9366 | 0/5 |
| Assault Rifle | 74 / 79 / 38 / 35 / 22 / 65 | 313 | 5448 | 0/5 |
| Scythe | 189 / 66 / 29 / 34 / 37 / 69 | 423 | 6823 | 0/5 |

- Echo shots deal 52-68% of the damage with every weapon; the weapon itself
  30-36%, detonations 2-16%. A weapon's strength is mostly how well its
  echoes copy it.
- Assault Rifle is the clear outlier: about half the DPS of the others at
  every boss and 3.6× Buckshot's fight time. It leans on detonations the
  most (16%).
- Scythe vs Antaeus averages 189 s (worst 355) while its DPS at spawn is
  normal: the bot keeps out of Antaeus's craters and leap marks and so out
  of the Scythe's 182 px reach. Part of that is the bot's melee play, part
  is a real question for the fight: can a melee weapon stand where Antaeus
  lets you stand?
- Heavy Pistol is slow early (Antaeus 62 s) and catches up from Hydra on.
  Lightning is fine until Typhon (61 s, worst 118).
- The survival arm barely separates the weapons: nearly every run dies on
  map 1 at 3-4 min to Ker (blast or touch), whatever the weapon. Early
  survival is the crowd, not the gun.
- The default Pistol is not a pure weapon: started with the default gun,
  the run is still offered the weapon openers and the builder takes one, so
  its row is a mix.

### Passes 2 and 3

Changes from that pass and the third pass after them (same seeds, 80 runs,
no errors):

- Fire cadence keeps the overshoot (up to a frame): fast guns had fired
  well under their rate. Assault Rifle: base pellet scale 0.48 -> 0.60, Hot
  Barrel 1.14 -> 1.24 per level (average heat while playing measured
  0.15-0.31).
- Ker's blast goes off 0.5 s after death with its ring on the ground. A
  first try, auto-aim skipping a Ker in blast range, made it worse (Ker
  lived at the player's feet until something else killed it) and was
  dropped.
- Antaeus: stuck 1.2 s after a stomp (no contact damage, no attack), the
  stomp is one hit with a short burn, and no slam at a player within stomp
  range. The Antaeus playbook plays that window for melee.

| Weapon | Offense sum, pass 1 -> 3 (s) | Normal runs won, pass 1 -> 3 |
|---|---|---|
| Buckshot | 87 -> 81 | 1/5 -> 4/5 |
| Laser | 139 -> 93 | 2/5 -> 3/5 |
| Burst Fire | 118 -> 100 | 1/5 -> 4/5 |
| Pistol (default) | 165 -> 127 | 1/5 -> 1/5 |
| Lightning | 215 -> 144 | 0/5 -> 3/5 |
| Assault Rifle | 313 -> 148 | 0/5 -> 0/5 |
| Heavy Pistol | 170 -> 187 | 0/5 -> 0/5 |
| Scythe | 423 -> 319 (Antaeus 189 -> 75) | 0/5 -> 3/5 |

Ker damage in normal runs (Pistol, Heavy Pistol, Buckshot, Burst Fire):
7.5 -> 5.3 per minute, deaths to Ker 8 -> 4 of 20. Still open: Assault
Rifle and Heavy Pistol are slow early (Antaeus 46-63 s) and win no normal
run; Scythe is last on offense.

### Pass 4

Fourth pass (13 Oct 2026, the three weak weapons only, same seeds, no
errors). Heavy Pistol and Assault Rifle deaths were all boxed in between
Antaeus and the Lion (bot slowed, every direction costly). Every bullet
pushes an enemy the same amount, so the slow triggers also held the crowd
back the least.

- Heavy Pistol: opener fire rate 0.38 -> 0.46 and one free pierce again
  (Armor Piercer still +2).
- Assault Rifle: base pellet scale 0.60 -> 0.72, fire rate 2.2 -> 2.5.
- Scythe: Whetted Edge 1.16 -> 1.26 per level (its only damage growth).

| Weapon | Offense sum, pass 3 -> 4 (s) | Normal runs won, pass 3 -> 4 |
|---|---|---|
| Heavy Pistol | 187 -> 117 | 0/5 -> 3/5 |
| Assault Rifle | 148 -> 163 | 0/5 -> 2/5 |
| Scythe | 319 -> 200 | 3/5 -> 3/5 |

Assault Rifle's offense number moves 143-163 between runs of the same build
(its Typhon fight is noisy); read it as unchanged. Scythe's Typhon (42 s,
others 7-20) is the fight's design: armoured outside its windows and roars
that push you away from him, which a melee weapon pays for.

## Skill profiles

Three profiles: good, medium and weak. Skill changes only what the bot sees
and how fast it reacts: decision interval (3 / 6 / 13 frames), position
noise, the chance of noticing a shot, how well it uses detonation, whether
it holds aim on the boss. Clearance and horizon are the same in every
profile. A first version gave the good profile more clearance; in a crowd
every direction then counted as a hit and it played worse than medium.

Card policy is separate from skill: **builder** follows the weapon's card
family, **random** takes cards at random.

## Reading the report

| Result | Meaning |
|---|---|
| victory | Typhon died |
| focus done | the focus boss died |
| death | died; the last hit and the active boss say to what |
| time up | the run's time limit was reached |
| stuck | run clock stopped for 90 s, a decision screen stayed open after presses, or a boss fight passed 10 min. **Fix these.** |
| crash / timeout | the process died or hit the per-run timeout (reported with the log tail). **Fix these.** |

Also worth reading: every engine or script error (deduplicated), stalls
(wanted to move, did not for 2 s), long boss fights (over 5 min), who hurt
the player (by source; contact hits by enemy), and the first 40 hits with
what the bot saw: its direction, the cost it accepted, the nearest threats.

## What the numbers are for

Comparing. Run the same seeds before and after a change. A bot sees every
shot and never tires, so "the bot wins 3/8" does not mean the game is easy.
First calibration (11 Oct 2026): on medium skill the bot dies where the
phone runs in the playtest log died (map 1, 3-4 min, after Antaeus), and to
the same top killer (the death blast of Ker-type enemies). That makes its
death table worth reading as a design signal too.

First findings (11 Oct 2026, 32 runs, no engine or script errors in any of
them):

- With random cards the Nemean Lion fight drags on: 349 s on average,
  **558 s** at worst (built runs: 32 s).
- Exploders are the #1 killer for the bot and in the phone log alike.

## Playtest log

Every finished run on a device appends one line to a local playtest log:
counters the game already tracks, per-boss-fight deltas and, on death, the
last hit. It stays silent in headless runs, under the smoke check and the
simulations, and in the tutorial. The file is capped (200 KB, last 150
lines kept). It is copied off the phone from a debug build; the death cause
comes from the debug stack, so it is empty in release builds.

### Recent runs screen

A main-menu button, `SON KOŞULAR (Recent Runs)`, opens the last 15 runs
from the playtest log, newest first: date, weapon, time, level, kills,
result, and a RECORD tag for runs that outlasted every earlier line in the
log. Tapping a row opens one detail page built to fit a single screenshot:
headline numbers, echo kill share, death cause, the boss table (start,
duration, result, damage taken, echo share, plus health and DPS when the
log carries them), boss rewards and every card in pick order ("7  Forked
Tongue 2" = 7th pick, that card's 2nd level; the log stores no per-card
player level). The screen is read-only: corrupt lines are skipped, and a
missing log gives an empty-state message.
