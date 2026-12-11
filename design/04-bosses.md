# Maps and bosses

*Numbers and names as of version 1.3.*

## Boss doctrine

- **Every boss asks a question**, a *position* question, not a stat.
- **No bullet hell.** With 70 enemies on screen, bullets from five sources
  make unreadability, not difficulty. Boss attacks are **marked areas** with
  three phases: **mark → burn → scar**.
- **Don't pollute the screen**: every visibility idea must pass "look at one
  place".
- **Difficulty comes from taking you where you don't want to be**, not from
  damage.
- **One attack is not a boss**: the second move covers the gap the first
  leaves.
- **The phase asks the same question more often.** Below 50% health every
  boss switches to its rage values through one shared trigger.

| Boss | Question | What it tests |
|---|---|---|
| Antaeus | *Can you take his ground from him?* | Managing the ground |
| Nemean Lion | *Do you choose where he lands?* | Arena pillars, baiting his pounces |
| Hydra | *Are you killing it, or postponing it?* | Detonating an echo in a cut head's burning ring |
| Echidna | *Is your past only yours?* | Where you leave your echoes |
| Polyphemus | *Can you reach him unseen?* | Cover, angles and timing: the hot stake behind his eye |
| Typhon | *How well did you record your ten seconds?* | The whole game |

The order is deliberate: the **ground**, the **movement** on it, the **echo**
itself, then **stealth** (a boss that does not ask about the echo, so the
roster keeps more than one kind of question) — and the last one asks the
game's name.

## The October 2026 redesign

The redesign was agreed on 3 October 2026. Antaeus was the reference: simple
but distinct attacks, two phases that make the fight interactive. Every later
boss had to be more epic and more varied than the one before; Typhon had to
feel like a different game, the payoff of the run.

Playtest complaints it answered: fights ended in 13–49 s, before a boss showed
what it does; no boss taught its weak point (nobody would think of crashing
the Lion into a wall; the Hydra's three dots were unreadable); Typhon only had
the roar; bosses appeared out of nothing at a random spot 800 px from the
player; no boss had its own sounds.

### Shared rules

1. **Arena and entrance.** A boss is born at a fixed arena point: the map
   centre, or the nearest open spot to it. Ordinary enemies inside the arena
   radius scatter outwards so the entrance is readable. The camera glides
   from the player to the arena point (~0.8 s); the player is locked and
   invulnerable for the whole entrance. The boss plays its own entrance
   (2–3 s) together with its name card, then the player auto-walks towards
   the arena until the boss is in view, and control returns. If the player is
   already at the centre, they are walked ~450 px south first so the boss
   lands in front of them. The worst-case auto-walk stays under ~3 s on the
   largest map; the walk speed rises rather than the walk getting longer.
2. **Health from the player's damage — tried, then removed (10 October
   2026).** The rule was: at spawn, boss health = the player's measured
   damage per second over the last 60 s × the boss's target fight length,
   clamped between a floor and a ceiling (targets: Antaeus 35–50 s, Nemean
   50–70 s, Hydra and Echidna 60–80 s, Polyphemus 70–90 s, Typhon 2–3 min).
   The 10 October phone log showed real damage per second at boss spawn of
   Antaeus 287–394, Nemean 1922–2828, Hydra 6740, Echidna 9089, Polyphemus
   12103, Typhon 15360 — 4–8× what the simulations assumed, so almost every
   run sat on the 2.5× ceiling. Weak builds got long fights (a scythe build's
   Antaeus 102 s, a laser build's Nemean 96 s), while a strong shotgun build
   still faced 2.5× health everywhere: **build quality stopped mattering.**
   The 3 October runs with fixed health had fought every boss in 13–45 s.
   Boss health is fixed again (base health × difficulty; Typhon's base back to
   23500). Damage per second at spawn is still measured and logged.
3. **The boss teaches its weak point once by itself.** In the first cycle the
   weak point happens without the player doing anything right (the Lion's
   first chain ends in a pillar; the Hydra's first stump burns visibly...),
   with a big, distinct payoff (stagger, armour opening, gold damage numbers,
   its own sound). No tutorial text.
4. **Using the weak point pays loudly; ignoring it is slow, never a wall.**
5. **Phases add questions, not just speed** (from the Nemean Lion on). Each
   phase has 3–4 attacks mixing **control** attacks (push, pull, slow, zone
   denial, adds, closing rings, sight) and **damage** attacks (lunges,
   impacts, waves). The boss alternates them so a control move often sets up
   a damage move. Phase change = 1 s roar beat + a visible change in the
   arena.
6. **Every move has its own sound**, tuned for a phone speaker: energy in the
   mid band.

Each boss below was measured with a fight simulation at a fixed damage per
second, comparing a player who uses the weak point and dodges ("clever") with
one who only circles and shoots ("careless"). Numbers are fight length and
damage taken.

## Map skeleton

| Map | Arena (half) | Bosses |
|---|---|---|
| 1 — Dry Earth | 1800×1200 | Antaeus (120 s) + Nemean Lion (270 s) |
| 2 — Serpent Bed | 2400×1600 | Hydra (105 s) + Echidna (210 s) |
| 3 — Etna | 2800×1900 | Polyphemus (100 s) + Typhon (180 s) |

**The run is not split**
([decision 0004](../decisions/0004-one-run-maps-are-its-sections.md)): time,
level, upgrades and echoes carry over; a map transition runs the same
map-entry step as the first map, so there are no transition-only bugs. The
arena is built **around the player** (no teleport), boss clocks are **per
map**, and after Typhon the run can continue on an endless road.

**Arena bounds**: a **rectangle** (camera limits are rectangular); **clamp,
not push** (pushing fights the thumb). The edge is drawn in the map's colour;
spawn points are clamped; bosses spawn with a 260 px margin. A map-transition
check kills every boss and checks the spawned boss **type** against the map —
for a long time it didn't, and reported success while killing Antaeus three
times.

**Between maps** a veil falls and a **map gate** asks how you enter: the quiet
path, or the narrow path — the boss comes 40 s early, and beating it gives an
extra boss reward screen. The cost is time, the reward a choice, and the
answer depends only on your own state.

**Limbo** comes *before* that veil, after the gate boss of map 1 (Nemean Lion)
and map 2 (Echidna), never after Typhon. Order: boss dies → boss reward and
level-ups → limbo → walk out the door → veil, map name, gate. The field goes
quiet under a mist, the run clock stops, and the Sphinx asks one riddle: stand
on the right circle for a **fusion** (two owned cards become one stronger card
that exists nowhere else), stand on a wrong one and the Sphinx devours a level
of a random card, stand on none and nothing happens — only a wrong *bet* is
punished. Charon's altar is a small **obol** shop. Limbo replaced the riddle
gate that used to sit after the map gate. Full design:
[Limbo and the Sphinx](07-limbo-and-sphinx.md).

**Crowd during a boss.** On 24 September three playtesters each died before
killing Antaeus — to the crowd, not the boss. So **no waves spawn while a boss
lives** (no waves, surges or urns); enemies already there stay, the arena
slowly empties and the fight narrows to the boss. Wiping the field was
rejected: echoes make most kills and starving them at once would change the
fight. **Two bosses never overlap**, and the next one comes at least **30 s**
after the last one dies — a slow player used to meet the Lion the moment they
picked Antaeus's reward. Map 3 is the tightest (a mid-boss fight over ~50 s
pushes Typhon).

**Boss HP was calibrated on a phone run.** The simulators said 40–75 s; the 18
September run killed Antaeus in 19 s, the Lion in 10, Hydra in 12, Echidna in
15, Polyphemus's predecessor in 7, Typhon in 18. HP was scaled by
target/observed (mid-bosses 35 s, gate bosses 45 s, Typhon 80 s) — a linear,
one-run estimate, to be corrected by the next long phone run rather than by a
guess.

## Antaeus — map 1's mid-boss

Spawns at **120 s**, 800 px away; his entrance cracks the ground and he climbs
out of it. Gaia's son was stronger while touching the earth; Heracles won by
lifting him. The player can't lift him but can **break the ground** — and what
breaks it is **his own attack**: he marks where you stand, it bursts,
**cracked ground** remains, and he doesn't heal there. **You decide where the
crater opens.**

| Rule | Value | Why |
|---|---|---|
| HP | **4320** | 2600 → 4800 after the phone run (19 s → 35 s); 4800 → 4320 (−10%) after the next phone test |
| Speed | 90 (rage 110) | Was 70 — new players stayed away and he never reached them; still far below the player's 320 |
| Ground regen | 40/s | Below single-target damage: ignoring it is *slow*, not impossible |
| Slam | every 2.6 s (rage 1.7), mark 1.1 s (rage 0.85) | Room to dodge and shoot between marks |
| Slam range | **900 px** | 620 was already past bullet range (sensitivity 0%); shrinking it would open a safe pocket |
| Crater | 90 px, 1.5 s burn, 30 damage; scar 25 s | Smaller than Ker's 105: a ground decision, not a trap; timed, so placing it is timing |
| Contact | 18 | Standing on him shouldn't be free |

**The slam is a line**, from his feet to where you stood: myth (his power is
contact), readability (it shows its origin), play (it breaks *his* ground too,
if you draw him close). The body of the line is thin and weak (62% radius,
45% damage), the tip full. In rage it opens **three rifts** 38° apart. Out of
range the timer doesn't reset.
→ [The slam is a line](../journal/2026-09-05-slam-is-a-line.md)

**Return to Earth** (at 60% and 30% health) covers what the slam leaves: the
slam has range, the leap has none. He jumps off-screen, the mark tracks you,
then **locks** for the last 0.9 s (at 0.5 s, escaping 180 px with 160 px of
movement was impossible); he lands in a 180 px crater (45 damage) that stays
40 s — he forbids himself where he lands. A jump, not a charge: a charging
Antaeus does the Minotaur's job, a jump plays the myth backwards. Health
thresholds, so close fighters see it too; untargetable in the air.
→ [Return to Earth](../journal/2026-09-08-antaeus-tuning-return-to-earth.md)
(also the fight measurements: HP was the only lever on fight length, and
ground regeneration barely works — his own slam keeps breaking his footing).

**Stomp** covers his feet: within 240 px he marks a 190 px circle (0.75 s,
every 5 s, rage 3.6 s) that breaks his own footing for 12 s — provoke it and
step out, and he stands on cracked ground.

**Cracked ground slows walkers**: ordinary enemies to 0.55, the player to 0.80
(the difference is deliberate, or relative speed wouldn't change); bosses
exempt. → [Cracked ground slows](../journal/2026-09-09-cracked-ground-slows.md)

**Visibility.** Healing shows as roots at his feet that go out on cracked
ground; the boss bar shows healing at the speed of damage; cracked ground is
drawn dead (no pulse). The crater was once invisible on the phone — not a
contrast bug but **draw order**: the terrain layer sat over all hazards. Now
ground < terrain < hazards < creatures, guarded by a smoke-check test. The rim
is ash grey, separated from his clay by **chroma** (0.04 vs 0.33), so it holds
for colour-blind players.
→ [Crater rim colour](../journal/2026-09-07-crater-rim-colour.md)

In the redesign Antaeus was the finished reference: his health dropped ~10%
and he gained the entrance; his moves stayed.

## Nemean Lion — map 1's gate boss

*"The hide no blade cuts."* Spawns at **270 s** at the arena point.
**Entrance** (3 s): a roar off-screen, he runs in from beyond the camera's
edge, lands in one long pounce and **five stone pillars** rise around him.
Auto-aim already takes shooting away, so the boss's decision must be
**position**: the Lion circles at mid range and hunts with pounces. Before
each pounce he locks his direction and an orange line shows the real path;
once launched he can't turn. **You pick where it ends**:

- **Empty ground:** the chain continues; 0.9 s recovery after the last pounce.
- **A pillar:** **3.0 s** stagger, hide open; three crashes break a pillar,
  its rubble stays cracked ground for 12 s, it rises again after 22 s.
- **Arena wall:** **2.8 s** stagger, hide fully open.
- **Cracked ground:** **3.6 s** stagger — Antaeus's craters and the Cracked
  Ground reward count too, so the previous fight feeds this one.
- **An echo:** it shatters and the chain ends, but the hide stays closed — the
  echo is safety, not a damage window.

A pounce that would open the hide shows a **gold claw** where it ends. Every
stagger uses the shared weak-point payoff (gold numbers, hit-stop, shake).

**Why pillars** (3 October 2026). Playtest note: "I crashed the Lion into a
wall, but if I hadn't known I would never have thought of it." A wall is the
edge of the map; a pillar stands in the middle of the fight. **The first
chain's last pounce goes for a pillar by itself** (teaching, 3.8 s stagger,
gold burst), so nobody has to guess. **Heracles' grip:** while he is
staggered a gold ring (190 px) shows; standing inside it doubles every hit he
takes, echoes' too. Pillars are solid for the player and ordinary enemies but
**not for bullets**: auto-aim would fire into them and read as a jammed gun.

| Rule | Value |
|---|---|
| HP | fixed, 5000 × difficulty |
| Speed | 280 — below the player's 320, but he doesn't lose you |
| Pounce | windup 0.75 s, 720 px/s × 0.95 s = **684 px**, chain of 3, 2.0 s between attacks |
| Hide | 45% of damage passes; full damage while staggered, ×2 inside the grip |
| Swipe | Player within 160 px: 0.62 s marked 150° arc, radius 180, 20 damage, 3 s cooldown |
| Roar cone | 90°, 520 px, 0.7 s telegraph; pushes the player back (2.4 × speed, 0.35 s), no damage, two pounces follow |
| Phase 2 (50%) | 1 s roar: shock ring, broken pillars rise again, all glow; chain of 4, 1.3 s between attacks |
| Pillar dive | leaps onto a pillar, tracks 0.45 s, line locked 0.75 s, dives 1500 px/s up to 1300 px, 30 damage; ends in another pillar → **4.5 s** stagger |
| Encircling | full circle round the player in 1.1 s at ~230 px; the 56 px scratched band slows to 0.45 for 5 s; a 75° gap (where he leaps) is the exit; two pounces follow |

**Control sets up damage** (shared rule 5): phase 1 alternates *chain* and
*roar → pounces*; phase 2 cycles *encircle → pounces, dive, chain, roar →
pounces, dive*. Measured at the same damage per second for both: a player who
baits pillars, dodges and stands in the grip finishes in **~63 s** taking ~17
damage; one who only circles and shoots takes **~100 s** and ~104 damage
(before the redesign: 119 s / 133 s).

The pounce distance decided the old fight: at 468 px one pounce in nine
reached a wall, at 684 px three in three turned into staggers. The swipe
covers the space under him; at 0.62 s it's dodgeable.

**The Sphinx** is no longer a boss. Its riddle was pulled out of the flow
twice for the same flaw — a quiz opening in the middle of a fight — so it now
sits in limbo between maps (see "Map skeleton").

## Hydra — map 2's mid-boss

*"Cut one, two grow."* Spawns at **105 s** at the arena point. **Entrance**
(3.0 s): a swamp pool forms and ripples, the headless body rises out of the
water, then the heads push out of its neck stumps one by one and roar; the
pool stays.

**The heads are real** (4 October 2026). Playtest note: "what do the three
balls on the hydra's head do, I keep shooting at random and it dies
eventually." The body has three stumps and real heads grow on them: they sway,
turn to face the player and stretch their necks when they lunge. Each head is
a target with its own health and a small bar, so auto-aim and every weapon hit
heads. While a head is up, the body is not a target (otherwise auto-aim locked
on the nearer body and every shot hit its plates); its closed plates deflect
whatever reaches it.

**Weak point — cut one, two grow.** A head at 0 falls, its stump smokes and a
burning ring (195 px) lies on the ground in front of it. An echo detonated
inside it within 5 s **cauterises** the stump: gold numbers for 3 s, the
other heads take ×1.5 and flinch, the body is seared for 13% of its health.
Otherwise **two heads grow back** (6 at most, two per stump), each at half
health; a regrown head dies for good when cut (fatigue 0.5, floor 0.30), so
each original stump costs at most one head plus two half heads and ignoring
the mechanic is slow, never a wall. More heads mean more lunges, so the
punishment is visible. **The first cut teaches it**: an 8 s, 250 px ring in
the detonate button's teal laid over the echo nearest the stump, the stump
glowing, an arrow over every echo inside it, and no move starts meanwhile.

| Rule | Value |
|---|---|
| HP | fixed, 4600 × difficulty; each head 10% of it |
| Size | 245 px on screen (1.6× the old 153, under Typhon); heads ~140 px on a drawn neck, light rim, white hit flash, a bar over a head once it is hit |
| Phase 1 | body locked behind plates; moves 1.6 s apart: *globs, lunge, pull → lunge* |
| Neck lunge (damage) | one line per living head (the fan narrows as heads multiply), 0.8 s mark, reach 640, 22 damage, one hit; backing off clears the tip |
| Poison globs (control) | one per head (2–4): pools on the player, either side and between, 72 px, 18 dps, 5 s; the way back stays open |
| Swamp pull (control) | 0.8 s swirl, then 2 s dragging the player in at half their speed; followed by a lunge (phase 1) or the tail ring (phase 2) |
| Phase 2 | every stump cauterised or dead: 1 s roar, the marsh spreads, the golden Immortal Head rises, plates fall, speed 62 → 92; *spread, cone, pull → tail*, 1.3 s apart (0.9 below 30%) |
| Venom cone (damage) | the golden head sweeps a 39° cone 1.9 rad across the player in 1.3 s after a 0.85 s mark, 480 px, 8 per 0.2 s tick (≤ 4) |
| Tail ring (damage) | 1.0 s mark: the ground all round the body to 340 px but one 54° gap (exit posts and arrows), 20 damage and a push |
| Spreading pools (control) | three pools, each creeping outward two more steps |

Measured (850 dps at difficulty 5.25, 3 seeds, echoes replaying the path and a
fresh echo after each detonation as in the game): a player who detonates
echoes in the rings and dodges finishes in **~61 s** taking ~66 damage; one
who only circles and shoots takes **~98 s** and ~470 damage (before the
redesign: 93 s and 98 s, both untouched).
→ [Hydra](../journal/2026-09-10-boss-hydra.md)

## Echidna — map 2's gate boss

*"Mother of monsters."* Spawns at **210 s** at the arena point. **Entrance**
(2.8 s): the ground cracks and caves in, a dark pit opens with eggs pushed up
round its rim, she rises out of it and slithers forward; the nest stays behind
her for phase 1. She gives birth **on your echoes**: every 7 s a **birth
mark** (1.3 s) appears on one and a child comes out — Cerberus, Chimera,
Gorgon or Ker, weighted towards what you killed most, up to 4. Each living
child adds **serpent armor** (−12% damage to her, up to 4; shown as scales
above her).

**The weak point** (3 October 2026): detonating the echo under a birth mark
cancels the birth **and throws her into pains** — 4 s stunned, her scales
open, serpent armor ignored and **every hit lands ×2** (echoes' too), gold
numbers, a gold link from the broken mark to her. Outside the pains her
**scales** let 80% through; the plates pulse teal while a mark sits on an
echo. Before, the birth just failed silently. **The first birth teaches it**:
it goes to the echo nearest the player, counts 2.6 s instead of 1.3, glows in
the detonate button's teal with ripples and an arrow, and nothing else starts
meanwhile; its pains last 4.6 s. An echo that only fades under the mark still
cancels the birth quietly, without pains. No echo: the birth happens next to
her.

| Rule | Value |
|---|---|
| HP | fixed, 9900 × difficulty |
| Size | ~402 px tall (×1.7), so the gate boss out-sizes the Hydra |
| Scales | 80% passes outside the pains, ×2.0 in pains; with 4 children she takes 0.80 × 0.52 = 42% |
| Phase 1 | static in front of the nest; moves alternate *fan* and *embrace → fan*, 1.8 s apart; births and the venom trail keep their own clocks |
| Venom trail (control) | on **your past path** every 6 s, 4 marks, 70 px, 20 dps; paused during the embrace, the pains and the lesson |
| Embrace (control) | her tail rises in a ring round the player (300 px), closes to 70 px in 2.1 s; the coil is a **wall**, one 0.9 rad gap (bright posts, arrows) faces sideways and into the arena; still inside when it closes = 18 damage |
| Spit fan (damage) | 5 venom shots 17° apart, lanes track 0.45 s then lock 0.35 s; 520 px/s, 10 damage; at mid range a ~70 px slot stays clear between lanes |
| Phase 2 (50%) | 1 s scream: shock ring, the nest caves in (eggs crack); cycle *burrow, shadow, embrace → shadow, burrow, shadow*, 1.4 s apart; births every 5 s (max 5); venom trail off (the dirt trail replaces it) |
| Burrow (damage) | sinks 0.55 s, a dirt trail chases at 270 px/s for ≤ 2.2 s, fixed 0.6 s telegraph, erupts (120 px, 24 damage, push) and leaves a pit (cracked ground, 6 s); underground she takes 25% and deals no contact damage — at most ~3.4 s per dive |
| Children's shadows (damage) | a ghost Lion pounce (the Lion's locked line, arrows and claw, then a dash at 1500 px/s) or a ghost Hydra neck lunge (a band from a hole), track 0.5 s, locked 0.5 s, 20 damage; below 25% both at once, crossing |

Measured (1200 dps at difficulty 6.3, 3 seeds): a player who detonates marked
echoes, leaves the embrace through its gap and dodges locked lines finishes in
**~60 s** taking ~76 damage; one who only circles and shoots takes **~94 s**
and ~310 damage (squeezed by every embrace). The first reading of "full
damage" in pains (only "no serpent armor", no scales and no ×2) gave 71 s
against 79 s — not a loud payoff, so it was raised. Before the redesign the
same simulation gave 71 s / 0 and 74 s / 48: a damage race with nothing to
answer.
→ [Echidna](../journal/2026-09-10-boss-echidna.md) ·
[Map 2](../journal/2026-09-10-map-2-serpents-bed.md)

## Polyphemus — map 3's mid-boss

*"The blind giant."* The Cyclops Odysseus blinded (4 October 2026). He
replaced Kyklops, a smith whose answer was Detonate Echo again — the fourth
echo question in a row. Polyphemus is built on stealth and movement, not on
echoes, so the boss line keeps more than one kind of question.

Spawns at **100 s**, marching in from the north edge, every step shaking the
screen, and sets up his forge 300 px to the player's side of the arena point,
so the **hot stake** glowing in it is on screen through the entrance and never
on the auto-walk path. His **eye cone** (57°, 640 px) sweeps ±92° round the
last place he saw or heard you; held in it for 0.8 s you are **locked** and get
a rock (24 damage) — or a stomp up close. The rock stays as **cover**: it cuts
the cone, takes his next throw and crumbles in 26 s. A **ram stampede** (a
1120 px column of rams with one 200 px gap) shoves you towards him.

**Weak point.** Walk over the stake, reach him **outside the cone** (behind
him or round a rock) and touch him: **blinded** 6 s, plates open, every hit
×2.2. Touched while he sees you, he snatches it back into the fire and shoves
you off. It reheats in 15 s. The first pickup is the lesson: he turns his eye
away for 9 s, a teal arrow shows his back, and no move starts. Outside a stun
his plates let 58% through.

The cone's centre turns at 0.6 rad/s — slower than a player circling him, so
his back can be won by moving. At 1.2 rad/s the clever simulated player never
got behind him.

At **half health** he is blind for good and hunts by **sound**: footsteps
every 3 s, a detonated echo at once — he charges it, and a rock in the way
stuns him 4.5 s (detonate an echo behind a rock). The first charge is the
lesson: a rock falls between you with a thud, he charges it and crashes. Rock
rain (never on the line between you and him — a rock there is the player's
doing), shock rings with a moving gap (rocks shadow them; they rehearse
Typhon's waves) and the stampede round it out.

Measured (1200 dps): stake-and-rock player ~71 s / 251 damage, one who only
circles and shoots ~114 s / 498.

## Typhon — map 3's gate boss

*"The one who made the gods flee."* Spawns at **180 s**, the last boss
(redesigned 4 October 2026). **Entrance:** the Etna crater at the arena point
erupts, the sky darkens, he rises out of the lava; the camera pulls back (zoom
×0.88) and leans towards him for the whole fight. He **stands still** in his
crater. Armor lets **60%** through; a **detonated echo** opens a 4 s
**window** at full damage with gold numbers (overlapping windows +75% each);
the first window opens by itself on a scripted echo burst (the lesson). Four
stages, each a 1 s roar beat plus a visible change of the arena and the sky:

- **A hundred heads**: the roar wave (slices; an echo's back is cover), head
  strikes on you and an echo, **serpent heads** that burst out near the
  view's edge, rear up and bite straight across along a drawn line (killable;
  a kill sears him 2%).
- **Storm (65%)**: the rotating wind, **mountain chunks** that land, roll and
  stop as cover the roar breaks on (two waves break one), the 6-slice roar.
- **Etna (30%)**: glowing lava veins and lava rain, the double roar, **Zeus's
  thunderbolts** (the bolts the Cyclopes forged): standing in a lit ring
  charges you and your next detonation opens an **8 s big window** (×1.6).
- **Burial (10%)**: a lava ring closes in, everything comes faster.

Every stage is one cycle of moves, so control and damage alternate (serpents
→ roar, chunks → roar, bolts → double roar).

Decisions made on the way:

- **Armor 0.22 was a wall.** It made the careless player ~3× slower; the
  redesign uses 0.60, so ignoring the windows costs ~1.5×.
- **A bolt ring gives its charge once.** The simulation found a charged player
  re-charging in the same ring and chaining 50 big windows.
- **Damage per move was cut ~65%** in the review round, so the careless player
  stays near 2× Polyphemus's careless damage and a dodging player survives on
  a map-3 health pool: roar 28 → 6, head strike 30 → 8, lava 26 → 6, serpent
  24 → 5, chunk 24 → 6, burial 10 → 4 (all × difficulty, ~×3.7 at Typhon).
- **The Burial leads with the ring.** There the roar slices' fill halves and
  their edges are drawn, and the lava veins dim, so the ring and the slices
  read first.

Measured (1500 dps, difficulty 8.75): a player who uses windows, rings and
cover ~150 s / 271 damage; one who circles and shoots (the same careless
policy as for Polyphemus) ~231 s / 943; one who dodges but ignores the weak
point ~237 s / 535. Before the redesign the careless player did not finish in
420 s.

## Boss rewards: three paths

[Decision 0011](../decisions/0011-fusion-cards-in-the-shop.md). When a boss
dies, a rare-card level screen **no longer** opens and the echo reward is
**no longer** handed out without a choice; on its own screen you pick one of
three paths. The 50% heal stays.

| Path | Gives | Per boss |
|---|---|---|
| **ECHO PATH** | The boss's power goes into the echo system | Cracked Ground, Echo Armor, Torch, Echo Lure, Heavy Blast, Scorched Ground |
| **NARCISSUS PATH** | The boss's power goes to you, weaker than his (~1.5 card levels) | Regeneration +1.2 HP/s, Thick Hide +40 max HP, Venom +20% damage, Experience +25% XP, Rage +18% fire rate, Light Step +12% speed |
| **TRADE-OFF** | Changes the echo's shape; the cost is on the card | **Silence** (no echoes, ×1.35 damage, +50 max HP), **Single Voice** (one echo, +35% power, +20 s life), **Chorus** (twice as often, cap +2, each 15% weaker) |

- **A separate queue, not a level**: it opens **before** the level screen; for
  a map's last boss **after** the veil and gate (under the veil it covered the
  gate).
- **One trade per run**: all three decide the echo's shape; two would cancel
  out or become meaningless.
- **After Silence** the echo slot turns into Narcissus and echo cards (fusions
  included) leave the level pool — no dead cards for an echo-less run.
- **Empty slots fill**: an unowned reward from the same path, else Narcissus,
  else a single **Breath** (full heal, not recorded).
- **Save**: each reward's position in the upgrade order is reapplied at
  exactly that point
  ([decision 0010](../decisions/0010-mid-run-save-splits-the-session.md):
  order matters).
- **Third identity**: patinated bronze, laurel frame, three portrait cards
  with path seals (rings / narcissus / opposing arrows) — never confused with
  stone (level), gold (opener/legendary) or purple (fusion).

**Echo-path rewards** answer **the defeated boss's own question** and are
always weaker than the boss. Design names in parentheses:

- **Cracked Ground** (Antaeus; designed as Gaia's Wound): echoes **rise
  once** — an echo whose life ends comes back in place with half a life,
  power restored, heat reset — and its birth spot becomes cracked ground
  (r=95, 14 s, no damage). At first it only cracked ground, which helped only
  against the boss you'd just killed and handed you his *weakness*. One rise
  because fading must happen; age is rewound rather than a new echo born
  (that would be a disguised refresh card); a gold ring marks a used rise. Its
  scar is weaker than his: enemies 0.85, player unslowed.
  → [Gaia's Wound](../journal/2026-09-07-gaias-wound.md) ·
  [The reward is weaker than the boss](../journal/2026-09-10-reward-not-as-strong-as-the-boss.md)
- **Echo Armor** (Nemean Lion; designed as Lion's Pelt): an ordinary enemy
  that hits your echo is staggered 0.8 s (the Lion's own is 2.8 / 3.6), 3 s
  per-enemy cooldown (or the echo is a wall), 46 px. The echo's third job: a
  *position*, a *ground statement*, now an *obstacle*.
  → [Lion's Pelt](../journal/2026-09-10-lions-hide.md)
- **Torch** (Hydra; designed as Iolaus's Torch): an enemy dying near an echo
  extends its life (bosses don't count, capped).
- **Echo Lure** (Echidna; designed as Serpent's Embrace): echoes pull
  ordinary enemies within 600 px towards themselves — which also makes them
  Eidolon bait.
- **Heavy Blast** (Polyphemus; designed as Brontes's Anvil in the Kyklops
  days): detonations hit 35% harder; radius unchanged, so "where do I leave my
  echo" keeps its value.
- **Scorched Ground** (Typhon; designed as Etna's Embers): a detonated echo
  leaves burning ground (150 px, 6 s, 22 dps) — a deliberate return to the
  first reward: the game starts with ground and closes with ground.
