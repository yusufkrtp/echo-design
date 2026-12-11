# The slam is now a line, not a single circle

*Journal entry, 5 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest note: *"Antaeus is definitely too strong, I died because I couldn't
cut him off. His attack should have a range. His HP could go down. And the
ground between Antaeus and us should break completely when he hits."*

All three were done; the last one is a **mechanic change**.

**Range (620 px).** The slam ignored distance: Antaeus hit every 2.6 s from
across the map, so moving away was *not* an answer, and his question ("can you
take his ground from him") became *"no, it's all his"*. The number sits just
above the player's bullet range (589): if you can shoot him, he can hit you. Out
of range the timer does **not** reset, or stepping in and out at the edge would
silence him forever. (Later raised to 900 px, see
[Antaeus tuning](2026-09-08-antaeus-tuning-return-to-earth.md).)

**Line crater.** The crater now runs from Antaeus's feet to where the player
stands. Three reasons:

- **Myth:** his strength is contact with the earth; Heracles beat him by lifting
  him off it.
- **Readability:** a lone crater raised "where did this come from"; the rift
  shows the cause.
- **Gameplay:** the rift also breaks the boss's own ground, a free opening, but
  only if you **pull him close**.

The line is built from overlapping circles, since the existing hazard system
already worked. The body of the line is thinner and weaker (62% radius, 45%
damage); the **tip**, where the player stands, has full radius and damage. A
full-damage body would be an undodgeable wall. The smoke check confirms the tip
is at the player and the root at the boss.

**The difficulty is not his own damage.** At 90 s the player has 3-4 upgrades;
the challenge is that he pushes you where you don't want to be **while the swarm
keeps coming**.

**The swarm thins but does not stop** (after phone play). At full density the
fight took two minutes and the boss became **background**, not a **stage**. The
fix touches the environment, not the boss's HP.

| While the boss is alive | Value |
|---|---|
| Population cap | ×0.5 (min 6) |
| Enemies per wave | ×0.5 (min 1) |
| Wave interval | ×1.6 |

Not zero: in an empty room his question ("can you watch your back on the
crater's edge") would vanish. Curse's cap bonus is inside the multiplier too: a
Curse player wants a **harder** boss, not an **invisible** one. Everything
reverts when the boss dies.

*Superseded (24 Sept): no waves at all while a boss is alive, plus a 30 s
breather after it.*
