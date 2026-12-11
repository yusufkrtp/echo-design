# Map 2: Serpent Bed

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

The map's identity is built by its **roster**, not its decor: the player notices
what a place looks like second, and *who* is there in the first second.

### The roster filter: defined, never wired

Each map always had a roster list, with a description of how it would work, but
**nothing read it**: all three maps spawned from one pool.

Now two filters stack: **the map says "who can appear", the unlock time says "who
is ready".** A type on the roster still waits for its time; otherwise a player
entering map 2 would see Ker in the first second. An empty list means no filter
(map 1 used one at the time: the whole game is introduced there).

### Why this roster

| Kept | Reason |
|---|---|
| Eidolon | The echo hunter. The map's whole question is the echo |
| Gorgon | Snake-haired; its palette belongs here. Its slow makes running to your echo expensive |
| Ker | Its explosions around eggs and echoes drive the player out of their position |
| Harpy | The only real "fleeing" type. Without it the map is all slow enemies and the pace dies |
| Cerberus | What hatches from Drakaina's egg is its head; having the parent on the map makes the link readable |

Left out: **Goblin** (map 1's baseline; the map would not feel different),
**Minotaur** (pure charge; does not speak to this map's question), **Empusa**
(its embers share the visual language of Drakaina's eggs; stacked, the screen
stops reading), **Chimera** (originally it shared a placeholder sprite with
Drakaina; both have their own sprites now, but Chimera is still out).

### Lamia: *"you are feeding your echo"*

The rest of the roster ignores the echo or **eats** it (Eidolon). Lamia **stands
next to** it and swells the longer it stays. Eidolon deletes the echo and creates
a **loss**; Lamia leaves it and creates a **threat**: **"your echo now works
against you"**.

Full after 6 s: damage ×1.7, speed ×1.35, body ×1.4. Not double: a **warning**,
not a punishment. Fullness reads through the silhouette, not a number (as with
Cerberus's breath plumes), and the collision circle grows too, so a full Lamia
really is a bigger target. It is also worth double XP: **both sides of the risk
are the same size.**

### Drakaina: *"where your echo stood is no longer yours"*

Drakaina lays eggs on echoes; 5 s later a Cerberus Head hatches. It can only lay
from 150 px, so it has to **walk** to the echo, giving the player a window to
cut it down. No new creature: **something familiar coming out of the wrong place
is more unsettling than something unfamiliar.**

**The egg is not a hazard, it is a CLOCK.** It deals no damage, so it does not
use the hazards' hot orange warning colour; otherwise every mark on screen would
read as danger. The countdown ring is borrowed from the hazards: the player
already learned that ring on Antaeus.

Two answers, **both already in the player's hands**: shoot the egg (it has
health), or **detonate the echo** under it. The second is a deliberate rehearsal
of Echidna's mechanic (from the boss design draft: *"if you detonate your echo
while the birth mark is showing, the birth has nowhere to happen"*): **Detonate
Echo gains a second meaning**, and the player reaches the boss knowing the
answer.

The egg has its own collision layer, which bullets hit. On the enemy layer the
whole roster would snag on it, Drakaina included.

### Ground

A green tint over map 1's ground was not enough; the map got its own tileset,
see [Map 2 ground](2026-09-10-map-2-tileset.md).
