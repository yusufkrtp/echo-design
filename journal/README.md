# Design journal

39 dated notes (5-16 September 2026) written as the game changed: what was asked,
what was measured, and what changed, with numbers as of each entry's date.

| Date | Title | Summary |
|---|---|---|
| 2026-09-05 | [Aim has a range too](2026-09-05-aim-range.md) | Auto-aim gained the weapon's own range (589 px plus a 12% margin), derived rather than typed in. |
| 2026-09-05 | [First minute, second pass: the problem was distance, not count](2026-09-05-first-minute-distance.md) | Spawning on a circle left enemies walking 5.4 s off screen; spawns moved to a margin outside the visible rectangle. |
| 2026-09-05 | [Magnet removed, gems made smaller](2026-09-05-magnet-removed.md) | Gems already chased the player, so the pickup-radius card was deleted and gems were made smaller. |
| 2026-09-05 | [The slam is now a line, not a single circle](2026-09-05-slam-is-a-line.md) | Antaeus's slam got a range and became a line crater; the swarm thins while a boss is alive. |
| 2026-09-06 | [25% damage: the measurement set the order](2026-09-06-25-percent-damage.md) | After the time gate, a sweep moved the damage card from ×1.25 to ×1.20. |
| 2026-09-06 | [The echo did not get weaker, the weapon grew](2026-09-06-echo-did-not-get-weaker.md) | The weak-echo feel came from the weapon snapshot going stale, not the aim cone; the cone stayed. |
| 2026-09-06 | [Knockback slows walking instead of adding to it](2026-09-06-knockback-slows-walking.md) | Knockback locked every slow enemy at the starting fire rate; it now cuts walking speed instead. |
| 2026-09-06 | [Time gate: the cap should ask "when", not "how many times"](2026-09-06-time-gate.md) | Power drifted 278× in 300 s; level caps now grow with time instead of only counting picks. |
| 2026-09-06 | [Upgrade tree screen](2026-09-06-upgrade-tree-screen.md) | A menu screen that reads the upgrade pool, and a phone-only layout bug found through the device log. |
| 2026-09-07 | [Antaeus and three-headed Cerberus: real sprites](2026-09-07-antaeus-and-cerberus-sprites.md) | Two boss-size sprites: hue moved off Narcissus's gold, Cerberus's heads marked with wisps, scale solved from screen size. |
| 2026-09-07 | [The card's fourth channel: shape](2026-09-07-card-shape-channel.md) | Rarity gained a shape channel: different corner radii and a halo on Legendary cards. |
| 2026-09-07 | [Crater rim colour: from clay to ash](2026-09-07-crater-rim-colour.md) | The crater rim moved from clay to ash grey so it separates from Antaeus by chroma. |
| 2026-09-07 | [The echo became a position](2026-09-07-echo-became-a-position.md) | In a bounded arena the echo replays where it was recorded and can be refreshed; the stalest echo goes first. |
| 2026-09-07 | [The fork gets its own screen](2026-09-07-fork-gets-its-own-screen.md) | Companion path choices left the random card pool and got their own screen at hatching. |
| 2026-09-07 | [Boss rewards: Gaia's Wound](2026-09-07-gaias-wound.md) | The first boss reward: echoes rise once and crack the ground where they are born. |
| 2026-09-07 | [Harpy took flight](2026-09-07-harpy-took-flight.md) | The Harpy got wings and a flap cycle, with scale chosen by screen area and a crowd test. |
| 2026-09-07 | [The roster started walking](2026-09-07-roster-started-walking.md) | Walk and attack clips for the roster, with rules for what a clip must keep and canvas alignment. |
| 2026-09-08 | [Antaeus tuning: measuring tool, Return to Earth, HP and range](2026-09-08-antaeus-tuning-return-to-earth.md) | A boss-fight simulation found distance and HP were the levers; Antaeus gained a leap attack and a longer reach. |
| 2026-09-08 | [The barrel should not fire before it turns](2026-09-08-barrel-alignment.md) | The barrel now waits until it is within 6° of the target before firing. |
| 2026-09-08 | [The cap really went down to 4](2026-09-08-cap-down-to-4.md) | A level-cap simulation, a label fix that missed the point, then caps of 4 with the power ratio unchanged. |
| 2026-09-08 | [The enemy cap was actually filling up late in the run](2026-09-08-cap-was-filling-late.md) | The enemy cap was full by 177 s; the maximum went 70 → 110 so intensity keeps rising to 5.5 minutes. |
| 2026-09-08 | [Why the ground was remade](2026-09-08-ground-regenerated.md) | Map 1's ground was remade so identity comes from hue and quiet from luma. |
| 2026-09-09 | [Cracked ground now slows whatever walks on it](2026-09-09-cracked-ground-slows.md) | Cracked ground now slows enemies (0.55) and the player (0.80), bosses excepted. |
| 2026-09-09 | [Minute 5-6 performance fix](2026-09-09-performance-minute-5-6.md) | The late stutter came from a hazard cap that leaked in same-frame bursts, not from bullets. |
| 2026-09-10 | [Map 2 gate boss: Echidna](2026-09-10-boss-echidna.md) | Map 2's gate boss gives birth on your echoes; health and rules set by a fight simulation. |
| 2026-09-10 | [Map 2 mid-boss: Hydra](2026-09-10-boss-hydra.md) | Map 2's mid-boss: heads that die near an echo stay dead, and fatigue keeps the fight finite. |
| 2026-09-10 | [Heating at a position: the barrel fills from two sources](2026-09-10-heating-at-a-position.md) | Barrel heat now also builds near your own echoes, so the rifle works for a moving player. |
| 2026-09-10 | [Nemean Lion's reward: Lion's Hide](2026-09-10-lions-hide.md) | The Nemean Lion's reward: ordinary enemies that run into an echo are staggered. |
| 2026-09-10 | [Map 2: Serpent Bed](2026-09-10-map-2-serpents-bed.md) | Map 2's identity comes from its roster, with two new echo-focused enemies, Lamia and Drakaina. |
| 2026-09-10 | [Map 2 ground: the Serpent Bed tileset](2026-09-10-map-2-tileset.md) | Map 2's ground is map 1's tileset with a palette swap that keeps per-pixel shading. |
| 2026-09-10 | [Mneme measured, and left alone](2026-09-10-mneme-measured.md) | A control arm showed Mneme was no longer the problem after crowding, so its numbers stayed. |
| 2026-09-10 | [Nemean Lion's sprite: making a four-legged boss](2026-09-10-nemean-lion-sprite.md) | A four-legged boss sprite built from one south-facing pose, picked by luma and scaled by area. |
| 2026-09-10 | [Position crowding: the same spot cannot be held twice](2026-09-10-position-crowding.md) | A stance simulation showed standing still stacked everything in one circle; overlapping echoes now lose power. |
| 2026-09-10 | [The reward is not as strong as the boss itself](2026-09-10-reward-not-as-strong-as-the-boss.md) | The reward's cracked ground slows enemies less than the boss's and no longer slows the player. |
| 2026-09-10 | [Two fonts: Pixelify Sans for headings, Fira Sans for body](2026-09-10-two-fonts.md) | A pixel font for large headings only and a sans font for all sentences, with a glyph scan of real card text. |
| 2026-09-11 | [Map 3: Etna, Kyklops and Typhon](2026-09-11-map-3-etna.md) | Map 3: an ash-and-ember ground, Kyklops teaches spending an echo, Typhon is pierced only by detonated echoes. |
| 2026-09-16 | [Cull priority: "seen", not "farthest"](2026-09-16-cull-priority.md) | Culling the farthest enemy removed slow special types unseen; unseen enemies are now kept first. |
| 2026-09-16 | [Lighting: the last layer that sets maps apart](2026-09-16-lighting.md) | A tone per map plus a player torch, corrected twice by screenshots and once by a frame-cost measurement. |
| 2026-09-16 | [Tutorial: without stopping the game](2026-09-16-tutorial.md) | Five in-play hint steps that close on doing, not reading, without pausing the game. |
