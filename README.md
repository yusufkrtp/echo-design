# Echo: design documentation

> Fight beside your own past.

![The echo is born behind Narcissus and replays his last ten seconds](media/echo-birth.webp)

**Echo** is a top-down survival game for Android, set in the Greek underworld.
The game records your last 10 seconds and, every 12 seconds, brings them back
as a turquoise echo that fights beside you: the same path, the same shots, in
the same place. Play well now, and your past fights for you later.

| | |
|---|---|
| Status | Closed testing on Google Play (version 1.3). No public store page yet. |
| Platform | Android, landscape. Built in Godot 4.7. |
| My role | Solo project: game design, systems and balance, playtesting, direction of art, audio and trailer, English and Turkish localization, release. |
| Scope | 6 bosses, 8 weapons, 100+ cards, 16 fusions, 3 worlds, 3 companions |
| More | [yusufkrtp.com](https://yusufkrtp.com) · [how I work](https://github.com/yusufkrtp) · [trailer (40 s, no sound)](https://yusufkrtp.github.io/echo-design/media/trailer-720p.mp4) |

This repository is the game's design documentation: why each rule and number
is what it is, what was measured, and what changed because of it. It holds no
source code.

## Start here

- [The echo mechanic](design/01-echo.md): why the echo is a position, not an escort, and how it aims.
- [Boss doctrine](design/04-bosses.md): every boss asks a question, a position question, not a stat.
- [One decision, measured end to end](journal/2026-09-06-time-gate.md): the time gate, and [decision record 0003](decisions/0003-upgrade-cap-tied-to-time.md) that fixed it in place.
- [How the game is tested](testing/test-bot.md): a headless bot that plays full runs and compares builds on the same seeds.

## Design doctrines

Every feature in the game answers to these:

- **A mechanic whose reward you cannot see does not exist for you.**
- **Don't pollute the screen:** information should rise when it is needed, not
  sit there all the time.
- **The difficulty multiplier raises the power, not the question.**
- **A choice with an obvious answer is not a choice.**
- **In a crowd one channel is not enough:** visuals, sound and text should say
  the same thing.

## Measured, then changed

Numbers below come from a test bot and from simulations, September and October
2026, before version 1.1. They are small samples (5 or 6 seeds for the bot runs; the two simulations
are single setups) and describe
the game at that time, not player behaviour.

![Power drift before the time gate](media/charts/c1-power-drift.png)

**The question:** a phone playtest said weapon builds felt overpowered by minute
two. **The measurement:** a simulation of the real upgrade pool showed the
ratio of player damage to enemy health growing 278 times in five minutes.
**The change:** an upgrade's level cap now also grows with run time, so early
levels are rationed
([decision 0003](decisions/0003-upgrade-cap-tied-to-time.md)).

![Weapon balance across tuning passes](media/charts/c2-weapon-passes.png)

**The question:** are the eight weapons equally viable? **The measurement:** the
bot, at medium skill, played every weapon through all six bosses on five seeds
(12-13 Oct 2026). **The change:** four passes, the last one re-running only the
three weakest weapons; the slowest weapon went from 423 s to 200 s for the full
boss set, and after the last pass every weapon won at least one of five normal
runs, where four had won none in the first ([test bot](testing/test-bot.md)).

![Damage taken with and without the boss playbook](media/charts/c3-boss-playbook.png)

**The question:** does playing a boss's weak point pay off? **The measurement:**
the same bot with and without the boss's playbook, six seeds, on the five
bosses that had a playbook (12 Oct 2026; Antaeus had none yet).
**The result:** it pays clearly in damage taken on Hydra, Echidna and Polyphemus.
On the Nemean Lion it halved the fight (29 s against 56 s) but did not lower
damage, and on Typhon it did not pay; in both, the extra damage came from one
seed. On the other bosses fight length barely moved: the weak point paid in
health, not yet in time.

![Echo share of total damage under three aim rules](media/charts/c4-echo-aim.png)

**The question:** the echo felt weak. Was it power or aim? **The measurement:** a
180-second simulation across four play styles showed an exact replay dealing
7-12% of total damage. **The change:** the echo keeps its recorded direction but
locks onto an enemy inside a 50-degree cone
([decision 0001](decisions/0001-echo-aims-with-a-cone-tolerance.md)).

The data behind every chart is in [`data/`](data/), and
[`tools/make_charts.py`](tools/make_charts.py) rebuilds the images from it.

## The bosses

| Boss | Question | What it tests |
|---|---|---|
| Antaeus | *Can you take his ground from him?* | Managing the ground |
| Nemean Lion | *Do you choose where he lands?* | Arena pillars, baiting his pounces |
| Hydra | *Are you killing it, or postponing it?* | Detonating an echo in a cut head's burning ring |
| Echidna | *Is your past only yours?* | Where you leave your echoes |
| Polyphemus | *Can you reach him unseen?* | Cover, angles and timing: the hot stake behind his eye |
| Typhon | *How well did you record your ten seconds?* | The whole game |

![Five boss fights](media/bosses.webp)

## What is in this repository

| Folder | Contents |
|---|---|
| [`design/`](design/) | 10 design documents: the echo, controls and feel, enemies, bosses, progression, difficulty, limbo, meta progression, visual and audio direction |
| [`decisions/`](decisions/) | 12 decision records for choices that are hard to reverse |
| [`journal/`](journal/) | 39 dated design journal entries (5-16 September 2026): what was asked, what was measured, what changed |
| [`testing/`](testing/) | The test bot and its results; the localization check |
| [`data/`](data/), [`tools/`](tools/) | Chart data and the script that draws the charts |
| [`GLOSSARY.md`](GLOSSARY.md) | The game's terms |

## Screens

| | |
|---|---|
| ![Key art](media/screens/hero.jpg) | ![Six bosses](media/screens/bosses.jpg) |
| ![Upgrade cards](media/screens/cards.jpg) | ![Weapons](media/screens/weapons.jpg) |
| ![Three worlds](media/screens/worlds.jpg) | ![Companions](media/screens/companions.jpg) |

![Gameplay](media/gameplay.webp)

## Status

- **1.1** (28 Oct 2026): meta progression, the endless road after the last boss,
  leaderboards (score and a daily run), achievements and cloud save.
- **1.2** (31 Oct 2026): new music for the menu, limbo, the final boss and each
  map; map and limbo ambience; refreshed sound effects and boss roars.
- **1.3** (3 Nov 2026): the game over screen fits the screen height.
- In progress: an iOS build.

The Google Play link will be added here when the public page opens.

## License and contact

Text and data: CC BY-NC-ND 4.0. Images, video, and the game's name, characters,
art and music: all rights reserved. Chart script: MIT. Details in
[LICENSE.md](LICENSE.md).

Yusuf Karatepe · [contact@yusufkrtp.com](mailto:contact@yusufkrtp.com) · [yusufkrtp.com](https://yusufkrtp.com)
