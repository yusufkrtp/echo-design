# Meta progression: whispers, seals, Wrath and the endless road

*Numbers and names as of version 1.3.*

What carries over between runs, and why. The first answer was "options, never
power"; closed-test feedback in October 2026 changed it to "capped power".
Both versions are kept here, because the second only makes sense against the
first.

## The whisper shop (options, not power)

`WEAPON` on the menu opens the shop: two shelves, **weapons** and **duo
cards**, both built from the same data the run uses. The shop was designed to
sell **options, never power**
([decision 0008](../decisions/0008-options-carry-over-not-power.md),
[decision 0009](../decisions/0009-options-are-bought-with-currency.md)): a
bought weapon is a starting choice, a bought duo still has to be drawn. There
was to be no "+10 HP" shelf.

Earnings: `kills / 6 + bosses × 35`, plus whispers found in urns, written only
on death (an abandoned run earns nothing). Prices: Heavy Pistol 250, Buckshot
500, Burst Fire 800, Assault Rifle 1200, Lightning 1500, Laser 1800, Scythe
2100; paid duos 200–300, three free. The constants came from one phone run and
were raised 1.67× on 28 October so that the whole shop (~35k) opens in about 30
runs (~1800 whispers for a full run). The currency's name is a placeholder,
kept in one place so it can be renamed everywhere at once.

## Why it changed

The first closed-test feedback (24 October 2026) and the design review
that followed asked for **reasons to start another run**. The goal became: whispers
buy real progress, the pool changes as a run grows, the road after Typhon has a
rhythm and a score worth chasing, and there is someone to compete with. This
supersedes the "options only" rule
([decision 0012](../decisions/0012-permanent-power-capped-by-capacity.md)).

### Decisions

1. **Permanent power, medium strength (~40% when fully built), in the style of
   Hades II's Arcana.** **Seals** (permanent cards) are unlocked and ranked up
   with whispers; a run can only equip seals up to a capacity called
   **Grasp**, which also grows with whispers. Groups: base stats, echo branch,
   card control. No death defiance.
2. **Gate: Nemesis's Wrath.** Entering map 2 and map 3 with Wrath above 0
   applies it on that map. Wrath is broken in steps bought with whispers.
   Everyone starts with full Wrath, including closed testers who had already
   beaten Typhon (their balances and purchases were kept). An in-run card is
   already called Curse, so this effect is called **Wrath** to avoid the clash.
3. **Keepsakes**: bought with whispers, one equipped at run start (on the
   weapon screen), swappable in limbo next to the Sphinx.
4. **Level-gated pool**: small step cards leave the pool after player level
   30; new late cards enter at levels 20 / 35 / 50.
5. **Duo clarity**: an in-run hint ribbon on parent cards, an "upcoming duos"
   list in the pause panel, a one-time explanation when the first duo card
   shows.
6. **Endless road after Typhon**: a steeper curve, elite variants of existing
   enemies (no new art), past bosses returning every 150 s.
7. **Score**: one combined score, shown on the game-over screen; personal best
   kept.
8. **Leaderboards**: all-time score and the Daily Challenge.
9. **Daily Challenge**: the same seed, weapon and day rule for everyone, one
   attempt per day, permanent cards and keepsakes off.
10. **The Sphinx's first visit**: a short introduction the first time the
    player reaches limbo.

## Design details

### 1. Seals (permanent cards)

Grasp starts at 6, maximum 20. Grasp step k (0..13) costs `100 + 60k`. A seal's
unlock price is `100 × its cost points`; rank 2 costs 2× and rank 3 costs 4× the
unlock price. Single-rank seals have one price. Equipping is free and changes
only between runs (on the weapon screen, or the `SEALS` screen from the menu).
The sum of all cost points (~40) exceeds the maximum Grasp on purpose: a full
build is always a choice.

| Seal | Group | Cost | Ranks (1 / 2 / 3) |
|---|---|---|---|
| Deep Root | base | 2 | max HP +10 / 20 / 30% |
| Sharp Voice | base | 3 | damage +6 / 12 / 18% |
| Light Step | base | 1 | move speed +5 / 10 / 15% |
| Pull | base | 1 | pickup range +20 / 40 / 60%, XP +5 / 10 / 15% |
| Stone Skin | base | 3 | damage taken −5 / 10 / 15% |
| Spring | base | 2 | regen 0.3 / 0.6 / 0.9 HP/s |
| Loud Echo | echo | 3 | echo starting power +10 / 20 / 30 points (45% base) |
| Long Breath | echo | 2 | echo lifetime +5 / 10 / 15 s |
| Unfading | echo | 2 | fade per step 15% → 12 / 9 / 6% |
| Early Voice | echo | 4 | echo interval −1 / −2 / −3 s |
| Crowded Voice | echo | 5 | echo cap +1 (single rank) |
| Redraw | cards | 2 | 1 / 2 / 3 rerolls per run on the level-up screen |
| Exile | cards | 2 | banish 1 / 2 / 3 cards per run (removed from the pool) |
| Wide Choice | cards | 5 | +1 offer on the level-up screen (single rank) |
| Fortune | cards | 3 | Rare / Legendary chance ×1.15 / 1.30 / 1.45 |

Seal effects apply once at run start, through the same paths in-run cards use
(no parallel stat system). The echo cap +1 had to respect the late-game
performance limits on echo count.

### 2. Nemesis's Wrath (gate)

- Two Wraths: map 2 (Serpent Bed) and map 3 (Etna). Level 3 at the start.
- Effect on that map at level L: enemy health and damage `×(1 + 0.40 L)`,
  bosses included; player max HP −15% × L for that map.
- Calibrated on 28 October 2026. It started at 0.20 and 10%. At full Wrath and
  no seals, 73% of the bot runs that reach map 2 die there. Harsher values did
  not stop the two strongest builds, and the gate is allowed to be broken by a
  great build.
- Breaking: map 2 steps cost 200 / 400 / 600 whispers; map 3 steps 600 / 1000 /
  1500. A step can only be bought after that map has been reached once.
- On entering a map with Wrath above 0, a 2 s HUD banner reads
  `NEMESIS'S WRATH · L`.
- The game-over screen after a death on a map with Wrath says how to break it,
  in one line pointing to the Seals screen.

### 3. Keepsakes

Price 200–600 each. One equipped at run start; swapped in limbo at a pedestal
next to the Sphinx. A keepsake is read where it acts, so a swap works at once.

| Keepsake | Effect |
|---|---|
| Mirror Shard | first 60 s of each map: damage +25% |
| Obol Purse | enter each limbo with +3 obols |
| Narcissus Seed | heal 20% after each boss |
| Broken Lyre | an echo's birth releases a shock ring |
| Hermes's Feather | move speed +10% |
| Hydra Fang | damage to bosses +20% |
| Golden Fleece | whispers found +50% |
| Echidna Scale | damage taken −10% |

### 4. Level-gated pool

- A card can leave the pool once the player's level is above a threshold. Set
  to 30 on the small step cards: More Wheels, Fast Spin, Wide Orbit, Armor
  Piercer, Double Barrel, Rear Piercer, Extended Mag, Tight Choke, Forked
  Tongue, Long Chain, Wide Sweep, Long Haft, Long Echo, Rising River, Scattered
  Voice, Featherfoot, Greed, Quick Hatch, Quick Shield, Nimble Bronze, Deep
  Memory, Warm Trail.
- A card can also have a minimum player level. The late cards are universal
  and add no new bullets (area pulses and rules instead, for performance):
  - Level 20: **Second Wind** (once per run, survive a lethal hit at 40% HP),
    **Crimson Harvest** (kills drop small heal orbs, 3% chance), **Giant
    Hunter** (damage to bosses and elites +15% per level, 3 levels).
  - Level 35: **Echo Storm** (every 8 s all echoes pulse a damage ring),
    **Time Rift** (every 30 s enemies slow 60% for 3 s), **Crystal Heart**
    (shield = 15% max HP, refills after 8 s without damage).
  - Level 50: **God Rage** (damage ×1.5, damage taken +25%), **Echo Choir**
    (echoes no longer fade, echo cap −1), **Endless Magazine** (fire rate
    +40%).
- When a late tier opens, the next level-up screen guarantees one card from it,
  with a `NEW` ribbon.

This is not the time gate ([05-progression.md](05-progression.md)), which is
about run time; this is about player level, so the long end of a run keeps
getting new answers.

### 5. Duo clarity

- On the level-up screen, a card that is a parent of an unlocked duo shows a
  small ribbon with the duo's name and the parent's level progress (e.g. 1/2).
- The pause panel lists `UPCOMING DUOS`: duo name and both parents with their
  current and needed level.
- The first time a duo card is offered, a one-time panel explains it: one short
  sentence and the two parent icons.

### 6. Endless road

- From Typhon's death (t0), the difficulty multiplier gains `(t − t0) / 60`;
  the spawn interval floor drops from 0.55 to 0.45 s; enemies per wave +1 per
  60 s; roster surges every 50 s instead of 70. The enemy cap stays at 110 for
  performance.
- **Elites**: chance per spawn `min(0.6, 0.08 + (t − t0) / 600)`. One affix
  each, shown by tint and 1.2× scale: Fast (speed +40%, blue), Armoured (HP ×2,
  grey), Enraged (damage ×1.5, red), Splitting (splits into 2 at death, green,
  counts against the cap), Echoing (death leaves a shock ring after 1 s,
  purple). Elite XP ×2.
- **Returning bosses**: every 150 s, a boss the player killed this run (not one
  of the last two) returns as `Echo: <boss>`, echo-tinted, with health `base ×
  difficulty × 0.6`. Reward: +40 whispers (added to the run's earnings) and a
  score bonus. The boss's own music plays.

### 7. Score

`score = kills + 500 × bosses + 2 × seconds + endless kills (counted a second
time) + 1000 × returning bosses + 3 × elites`. Shown on the game-over screen
with the personal best, which is kept. Daily runs use the same formula. The
endless road pays more than the route because its kills count twice.

### 8. Daily Challenge (`DAILY ECHO`)

- One seed per day; the weapon rotates daily across all 8 weapons (owned or
  not); one day rule from a list of about ten, for example Crowded (+2 echoes,
  half health), Storm (enemies faster, XP ×2), Glass Cannon (damage ×2, half
  health), Giants (enemy health ×2, XP ×2).
- Seals, keepsakes and Wrath are off, for a fair ranking.
- One attempt per day: starting the run uses it, and leaving counts as the
  attempt. The whisper reward comes once per day (normal earnings).
- The menu entry shows the day's weapon, rule and, if already played, the
  player's result.

## Mid-run save

`SAVE AND QUIT` writes the run; `CONTINUE` resumes it. What is split is the
**session**, not the run
([decision 0010](../decisions/0010-mid-run-save-splits-the-session.md)). The
save is a ledger (upgrades **in order**, level, HP, clock, map, counters, boss
rewards, companion, obols, fusions), not a snapshot of the scene; the world is
rebuilt on load. Echoes are not saved, on purpose. There is no saving during a
boss fight or a pending decision (the button stays visible and says why), and
the save is deleted as it loads. It is not a checkpoint: it promises no place to
return to after death.
