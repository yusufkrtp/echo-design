# Glossary

*Numbers and names as of version 1.3.*

Echo is a top-down survival game for Android, played in landscape. The player
is **Narcissus**. The core mechanic is an **echo** that replays the player's
last 10 seconds. These are the terms the design documents use, and what each
one means.

## The echo

**Echo** (lowercase, "the echo"):
A recording of the player's last 10 seconds of movement and shooting, born at
set intervals as an independent body that replays it exactly. It picks no
targets of its own, it only reads the recording; its depth comes from how well
the player played those ten seconds. Capital "Echo" is only the game's title or
part of a card name.

**Recording**:
The player's position and shot history over the last 10 seconds; the raw
material of an echo at birth. "Record a good ten seconds" is the game's
recurring advice: the recording's quality sets the echo's quality.

**Fading**:
A born echo losing strength over time, so echoes do not pile up and take over
the game. An echo keeps the damage it had at birth and does not keep up with a
player who grows stronger afterwards.

**Echo trail**:
The line on the map showing the ten-second path the echo is about to replay.
It strengthens from tail to head and, as the birth nears, brightens and pulses
to say "something is about to happen".

**Detonate Echo**:
The action that turns every living echo into a high-damage explosion at once
and births a fresh echo for the player. It turns fading from a one-way tax into
a "when do I spend it" decision. *Avoid* the old name "Break Echo": "break"
names what you lose, "detonate" names what you gain.

**Styx Ring**:
An upgrade family that opens a ring of continuous damage around echoes, turning
an echo from defenceless bait into a position worth holding.

## Player and aim

**Narcissus**:
The player character, a figure from Greek myth. He climbs out of the Greek
underworld toward the surface, through Dry Earth, the Serpent Bed and Etna,
past six bosses and the Sphinx who waits between worlds. The game records what
he does and returns it as a turquoise echo that fights beside him.

**Auto-aim**:
The barrel turning to the nearest valid target without the player deciding. It
moves the decision from "where do I shoot" to "where do I stand": the game wants
a position decision.

**Aim override**:
Steering the barrel by hand with the right thumb while held; on release,
auto-aim continues. Optional: the game is fully playable on auto-aim.

## Enemy roster

**Roster**:
All enemy types in the game. Each must ask a different "question" through a
different behaviour, not just different health or speed. The rule: an enemy
that differs only in stats is not an enemy, it is a recolour.

**Roster surge**:
Late in a run, the spawn pool locks to one type for a while: cheap variety that
raises the volume of an existing question without a new type. Only types that
count as familiar can enter it.

**Familiarity threshold**:
A type is not a roster surge candidate until a set time after its first
appearance, so "what does this enemy do" and "do you know it" are never asked
at the same time.

**Eidolon**:
An enemy that attacks the player's echoes instead of the player and speeds up
the fading of any echo it gets close to. It asks "will you protect your past?"

**Embers**:
The burning ground trail Empusa leaves behind, which outlives the enemy. It asks
"where will I be able to stand in a moment?"; an echo's replayed path can walk
blindly into it.

**Cracked ground**:
A temporary ground state left by Antaeus's attack; Antaeus cannot heal on it.
It slows ordinary enemies strongly (to 55% speed) and the player less (to 80%);
the gap is deliberate, so the crater still shifts relative speed in the
player's favour. Bosses are exempt. The effect outlives the boss for a while.

## Upgrades

**Family**:
One of the categories the upgrade pool is grouped into. Most have an
**opener** card; the family's other upgrades stay out of the pool until it is
taken.

**Opener**:
The card that first opens a family into the pool. Shown in gold, which means
"what comes next has changed".

**Fork**:
A decision point between two mutually exclusive branches of a family (the
barrel group, the companion paths). The chosen branch closes the other for the
rest of the run.

**Time gate**:
The rule tying when and how many levels of an upgrade can be taken to run time
("when", not "how many times"), so the player's power does not outrun enemy
durability in the first minutes.

**Cap**:
The maximum level of an upgrade. Saturated upgrades leave the offer pool so
they do not lower the chance of seeing a good one.

**Rarity**:
The tier that sets the size of an offer (Common / Rare / Legendary). It belongs
to the current offer, not to the upgrade. A Legendary equals taking the same
card three times and uses up that much of the cap.

**Curse**:
An upgrade that permanently strengthens enemies and raises the XP they drop:
the player sets the difficulty instead of the designer. Never offered before
second 180.

**Late cards**:
Cards that enter the pool only once the player's level reaches a floor, so the
long end of a run keeps getting new answers. Level 20: Second Wind, Crimson
Harvest, Giant Hunter; level 35: Echo Storm, Time Rift, Crystal Heart; level
50: God Rage, Echo Choir, Endless Magazine. Not a **time gate**, which is about
run time.

**Duo**:
A single-level pool card that can appear once both of its two parent cards
reach level 2; the parents stay. Shown in purple.

## Bosses

**Boss reward**:
A permanent gain taken by choosing one of three **paths** when a boss dies. It
does not mix into the upgrade pool and has no levels. Paths: the **echo path**
(the boss's power passes to the echo system, e.g. Gaia's Wound), the
**Narcissus path** (it passes to the player) and the **trade-off**.

**Trade-off**:
The boss reward path that changes the shape of the echo; at most one per run.
**Silence** (no echo is ever born, for damage and health), **Single Voice** (one
strong echo), **Chorus** (frequent but weak echoes). The cost is written on the
card.

**Antaeus**:
Mid-boss of map 1, from the mythic figure who grows stronger while touching the
ground. His attack marks where the player stands and turns it into cracked
ground. It asks "can you take his ground away from him?"

**Nemean Lion**:
Gate boss of map 1. It circles the player at mid range and hunts with
direction-locked lunges. It asks "are you the one choosing where it lands?"

**Pounce**:
The Nemean Lion's lunge, direction locked in advance. It cannot turn once
started, so the player chooses where it ends. Three in a row form a chain.

**Hide**:
The Nemean Lion's fur; while closed, only part of the damage gets through. Only
a stagger opens it (the myth's arrow-proof hide).

**Stagger**:
The state the Nemean Lion falls into when its pounce is steered into the arena
wall or cracked ground: the hide opens and it takes full damage. The fight's
only real damage window, shown by a white ring.

**Armour** (boss):
A temporary or conditional state that cuts most of a boss's incoming damage.
The Nemean Lion's is closed except during a stagger; Typhon's is pierced only
in a window opened by Detonate Echo. It slows a kill, it does not prevent it.

**Hydra**:
Mid-boss of map 2. Rises out of a swamp pool with three **heads** on the stumps
of its body. In phase 1 the body is behind closed plates; a cut head leaves a
**burning stump** that grows back as two heads unless it is **cauterised**.
When nothing is left on the stumps, phase 2 begins: the golden Immortal Head
rises and the body can be hit. It asks "are you killing it, or postponing it?"

**Head** (Hydra):
A separate, hittable target on one of the Hydra's stump sockets (two per stump,
six at most), with its own health bar. Aim, bullets and every weapon hit heads;
while a head is up, the body is not an aim target. A head regrown from an
uncauterised stump is weaker and dies for good when cut.

**Burning stump** (Hydra):
What a cut head leaves: a smoking stump and a burning ring on the ground in
front of it for 5 s (the first one longer, wider and teal: the lesson).

**Cauterised**:
A burning stump sealed for good by detonating an echo inside its ring. The
Hydra's weak point: gold numbers, the body seared, the other heads take more
for a moment. Not cauterised in time, the stump grows two heads.

**Iolaus's Torch**:
The Hydra's reward: an enemy that dies near an echo extends that echo's life.
Bosses do not count; it has a cap.

**Echidna**:
Gate boss of map 2 (Serpent Bed), "mother of monsters". She births her children
on the player's echoes, not on herself. She asks "is your past only yours?" She
stands still in phase 1 and relocates from half health.

**Birth mark**:
A mark Echidna opens on an echo; shortly after, a child comes out of it. It
cannot be hit: only the echo disappearing or the mother dying cancels it. Not
to be confused with Drakaina's **egg**, which is an object you can shoot.

**Serpent armour**:
Each living child of Echidna cuts the damage the mother takes. Shown as scales
on her body; a scale disappears when a child dies.

**Serpent's Embrace**:
Echidna's reward: echoes pull ordinary enemies within a radius toward
themselves instead of the player. Bosses are exempt.

**Polyphemus**:
Mid-boss of map 3 (Etna), the Cyclops Odysseus blinded. Built on stealth and
movement, not on the echo: his **eye cone** sweeps the arena and locks on what
it holds; rocks he throws stay as **cover**. Reaching him unseen with the **hot
stake** blinds him. From half health he is blind for good and hunts by sound: a
detonated echo draws his charge, and a rock in its way stuns him. It asks "can
you reach him unseen?" Reward: **Brontes's Anvil** (echo path) or **Blind
Rage** (player path).

**Eye cone** (Polyphemus):
The wedge of light his single eye throws on the ground. A target held in it is
**locked** (the cone narrows and reddens) and gets a rock; a rock in between,
or range, breaks the lock. An echo in the cone draws the lock first.

**Hot stake** (Polyphemus):
The stake glowing in his forge. Picked up by walking over it, it blinds him
when brought to him outside the eye cone (6 s stunned, plates open). Seen, he
snatches it back. It reheats in 15 s and cools in the hand.

**Cover** (Polyphemus):
A rock on the ground: it blocks his eye, his throws and his shock rings, and his
blind charge crashes into it. It cracks and crumbles with time.

**Brontes's Anvil**:
Polyphemus's echo-path reward: a detonated echo's explosion hits 35% harder.
The radius does not change; a bigger one would devalue "where do I leave the
echo".

**Typhon**:
Boss of map 3 (Etna), the last of the six. Rises out of the Etna crater at the
arena's centre and stands in it; the camera pulls back and leans toward him.
Armoured: normal bullets deal 60%, and a **Detonate Echo** opens a **window**.
Four stages: a hundred heads (roar, head strikes, **serpent heads**), Storm
(wind, **mountain chunks**), Etna (lava rain, double roar, **thunderbolts**),
Burial (the **burial ring**). Reward: **Etna's Embers**.

**Window**:
A temporary opening in Typhon's armour made by a detonated echo; while it
lasts, weapons deal full damage and the numbers come up gold. Windows can
overlap; they raise damage, not duration. A charged detonation opens the **big
window** (8 s, every hit ×1.6).

**Serpent head** (Typhon):
One of his hundred heads: it bursts out of the ground near the edge of the
view, rears up while its bite line fills on the ground, then bites straight
across it. A real target; killing one sears Typhon. Not the Hydra's **head**.

**Mountain chunk** (Typhon):
A rock he hurls in the Storm stage: it lands, rolls outward and stops as
**cover**. The roar wave breaks on it as it does on an echo, and two waves break
the rock. Not Polyphemus's rock.

**Thunderbolt ring** / **Charged**:
Etna stage: Zeus's bolts fall into rings of light; standing in a lit ring
charges the player (gold aura), and their next detonated echo opens the big
window.

**Burial ring**:
Typhon's last 10%: a ring of lava closing in from the edge of the fight;
outside it the lava burns and pushes back in.

**Etna's Embers**:
Typhon's reward: a detonated echo leaves a burning zone where it exploded
(150 px, 6 s, 22 damage per second). A deliberate return to Gaia's Wound: the
game starts with the ground and comes back to it.

## Limbo

**Limbo**:
The calm stop after the gate boss of map 1 and map 2, between the boss reward
and the map transition: no enemies, the run clock stopped, the Sphinx's riddle,
Charon's altar (the shop) and a door out. See
[design/07-limbo-and-sphinx.md](design/07-limbo-and-sphinx.md).

**Sphinx**:
Echidna's daughter. Not a boss: she sits in limbo and asks its riddle. She
belongs to no map.

**Riddle**:
The Sphinx's question in limbo, answered by standing on one of three circles
until it locks: right gives a **fusion**, wrong lets her **devour** a card
level, standing on none costs and gives nothing.

**Fusion**:
Two owned cards merged into one as the Sphinx's reward. The inputs keep their
levels but are **sealed** (never offered, sold or devoured again), and the
fused card adds a small new mechanic (an "echo of the shot": a burst, a repeat,
a split) plus a step past their caps. Only limbo gives it. Not a **duo**, whose
parents stay in the pool.

**Obol**:
Charon's coin, limbo's currency: earned from gate bosses and by selling card
levels, spent only at the altar, gone at run end. Not **whispers**, which
persist between runs.

**Devour**:
The Sphinx's price for a wrong answer: one level of a random removable card.

## Companion

**Companion**:
A special upgrade: one of three options is chosen and the other two are
locked. It grows over time, not instantly: born as an egg, it grows while
staying near the player's echoes.

**Egg**:
A companion's ungrown form. It feeds near echoes and hatches into the
companion at a set threshold.

**Amalthea**:
A companion with a shield slot that refills periodically and blocks the next
hit entirely, not by a percentage.

**Talos**:
A companion that drifts toward the nearest enemy and throws a spear, showing by
its position where the threat is.

**Mneme**:
A companion that strengthens shots within her reach; her fork asks whether she
stays with the player or goes to the nearest echo.

## Map and waves

**Spawn interval**:
The time between two enemy spawns. It shortens with run time down to a floor;
one of the levers that set the pace of difficulty.

**Enemy cap**:
The maximum number of enemies on screen at once. It grows with run time up to
a fixed limit.

**Difficulty multiplier**:
A factor that grows with run time (and Curse levels). It scales enemy health
fully, damage partly and XP fully. Rule: it raises power, not the question an
enemy asks.

**Wave**:
The spawn-interval unit in which new enemies enter together. Not a roster
surge, which is a special event that locks the pool to one type.

## Session

**Mid-run save**:
Writing an unfinished run to disk and continuing it later. It splits the
**session**, not the run: the same run continues with the same clock and
level. Not a checkpoint: it is deleted on death and on load. What the player
has earned is saved (upgrades **in order**, level, health, clock, map,
rewards), not the scene; the world is rebuilt on return.

**Blocked moment**:
A moment when saving is not allowed: a boss fight or a pending decision
(upgrade screen, gate, limbo). The button is not hidden; it states the reason.

**Updates page** / **What's new**:
A menu page listing what each game version brought, newest first. A returning
player sees its short form once, on the first launch of a new version; a fresh
install never does.

## Economy

**Whispers**:
The currency earned in a run from kills and bosses, kept between runs and spent
in the shop (weapons, duos, **seals**, **Grasp**, **keepsakes**, breaking
**Wrath**). Earnings are `kills / 6 + 35 × bosses`, plus what urns drop: a full
run pays ~1800, and the whole shop (~35k) is meant to open in about 30 runs.
The name is a placeholder. Since
[decision 0012](decisions/0012-permanent-power-capped-by-capacity.md) whispers
buy power as well as options, capped by **Grasp**.

**Seal**:
A permanent card bought with whispers, in three groups: base stats, the echo
branch and card control. Unlocking costs 100 × its Grasp cost; a seal has up
to three **ranks**, rank 2 costing 2× and rank 3 4× the unlock price. Applied
once at run start; equipped only between runs.

**Grasp**:
How many seal cost points a run may equip: 6 at the start, bought up to 20. All
seals together cost ~40, so a full build is always a choice.

**Keepsake**:
One per run, bought with whispers, picked on the weapon screen and swappable in
limbo. Read where it acts, so a swap works at once.

**Nemesis's Wrath**:
A gate on maps 2 and 3: at Wrath level L (3 at the start), enemies, bosses
included, get `×(1 + 0.40 L)` and the player's health is cut 15% per level.
Each step is **broken** with whispers, but only once that map has been
reached. Off in the Daily Challenge.

**Daily Challenge** (`DAILY ECHO`):
One run a day, the same for everyone: same seed, same weapon and one **day
rule** (e.g. Crowded, Storm, Glass Cannon, Giants). Seals, keepsake and Wrath
are off. One attempt: it is spent when the run starts.

**Endless road**:
What follows Typhon's death: a steeper difficulty curve, **elites** and
**returning bosses**. It pays more than the route (endless kills count twice
in the **score**).

**Elite**:
An enemy with one affix, tinted and 1.2× in size: Fast, Armoured, Enraged,
Splitting, Echoing. Appears on the endless road; double XP.

**Returning boss**:
Every 150 s on the endless road, a boss the player already killed this run
returns, echo-tinted and weaker; a reward of whispers and a score bonus.

**Score**:
One number for a run: kills + 500 × bosses + 2 × seconds + endless kills (a
second time) + 1000 × returning bosses + 3 × elites. The best is kept; Daily
runs use the same formula.

**Leaderboards**:
Two boards: Score (every run, all time) and Daily Echo (Daily Challenge runs
only). Submitted on game over; if the service is unavailable, nothing is
blocked.
