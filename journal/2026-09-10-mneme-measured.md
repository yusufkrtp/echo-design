# Mneme measured, and left alone

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest note:

> *"not moving and doing Mneme's echo build is way too broken: echo kills hover
> around 80% all the time if you pick Mneme's echo buff and never move."*

The first diagnosis pointed at Mneme. After
[position crowding](2026-09-10-position-crowding.md) landed, **nobody knew** how
much of the problem was still Mneme's, and touching it blind would repeat the
Nemean Lion measurement mistake, where armor turned out to be the wrong lever.

A control arm was added to the stance simulation: the same echo-first card
policy, minus Mneme's cards. The difference between the two arms is Mneme's real
contribution.

| Rooted echo build (90-300 s) | With Mneme | **Without Mneme** |
|---|---|---|
| Damage taken/s | 166.9 | **146.0** |
| Kills/s | 8.1 | **11.1** |
| Echo share | 66% | 58% |

**The Mneme arm is now worse.** Mneme's echo buff is no longer a multiplier:
overlapping echoes are already trimmed by the crowding penalty, and buffing five
echoes piled in one circle means scaling up a trimmed number.

Mneme's echo gain (0.60) and aura radius (230 px) were **not changed.** The
measurement says leave them; twice in this project a number tuned without
measuring had to be reverted (cap compensation, Armor Piercer).

> Note: Mneme's aura radius (230) is still wider than the crowding range (170),
> so two positions far enough apart not to penalize each other can still fit in
> one aura. A known tension, but it causes no problem in the measurement; if
> "Mneme is still broken" comes back from the phone, look here first.
