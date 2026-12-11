# Visual direction

*Numbers and names as of version 1.3.*

Echo is a pixel-art game on a phone held sideways. The visual rules below come
from one constraint: everything that matters for play must read at a glance,
in a crowd of 70 or more enemies, on a small screen. Only the rules that shaped
the result are kept here.

## Type

All text first used the engine's soft default font, and next to hard-edged
pixel sprites it looked like parts from two games. **The channels must say the
same thing.** Nine candidates were measured with a font probe against the
game's real strings and real box widths:

| Eliminated | Font | Reason |
|---|---|---|
| Turkish | Silkscreen, Workbench, DotGothic16 | Missing Turkish letters: a tofu box (□) on every screen |
| Overflow | Press Start 2P | Menu subtitle 792 px wide in a 560 px box |
| Legibility | Jersey 15, VT323, Handjet, Micro 5 | Narrow bodies; unreadable at 18 px on a phone |

**Two fonts.** Pixelify Sans is right at 92 px and hard to read at 18–22 px.
**Rule: the pixel font never goes below 30 px and never carries a sentence**
(menu title, HUD time, screen titles, damage numbers); everything else is Fira
Sans. The symbols `★ ◆ ⚠ ⚿` exist in none of the pixel fonts, so Noto Sans
Symbols 2 is the fallback.

| Decision | Why |
|---|---|
| One global theme | Scenes do not know the font at all |
| The theme does not set sizes | Each screen's font sizes are part of its layout |
| Pixel font: no antialiasing, hinting or subpixel positioning | The defaults blur pixel fonts; Fira Sans keeps them for legibility |
| No system font fallback | Otherwise a missing glyph is filled in by the desktop OS and the tofu box shows up only on the phone |

A font failure is silent (the game keeps running with a fallback font or tofu
boxes), so an automated font check verifies it instead of the eye. All three
fonts are under the SIL Open Font License 1.1. See
[Two fonts](../journal/2026-09-10-two-fonts.md).

## Rules for sprites

| Rule | Why |
|---|---|
| **The telegraph lives in the anatomy** | Sprites have no attack poses to lean on, so what an enemy will do has to read from its body |
| **Silhouette in the body, not an attachment** | Attachments vanish behind the body when it faces you |
| **Scale by area, not height** | A wide quadruped matched by height overflows the screen |
| **One 16-colour palette across all 8 directions** | Per-direction palettes shift colour as the sprite turns |
| **A sprite change is not a balance change** | Collision size never changes; sprite scale and offset are solved to keep screen size and foot point |

Collision scale × sprite scale stays within **0.80–1.38**, derived per enemy
type.

**Clips.** The Eidolon floats (it simply has no walk clip, not a special
case). **Attack clips only for types that really attack** (Minotaur, Chimera,
Antaeus); Gorgon and Ker have no attack *moment*. An attack clip overrides the
walk and **holds its last frame**: a repeating punch reads as "keeps hitting".
**Cerberus's three heads** did not read in most directions, so three flame
wisps are drawn in the same fan regardless of facing: an **iconic**, not
anatomic, sign. **The Harpy got a new sprite** after a pixel patch fixed its
mass but not the fact that it showed the wrong thing: *a pixel fix solves
reading problems, not design problems.*

## The weapon is in the hand

> Playtest note (phone): "It looks like he's shooting from his crotch."

**There was no gun in his hand**, only a red line from mid-body. The first fix
was five generic barrel silhouettes; they read as *a* gun but not as *these*
guns, so each weapon now has its own side-view sprite. Each sprite records its
grip (the hand, which is the rotation pivot), its muzzle and its size. The
sprite rotates a full 360° with the aim and mirrors vertically when aiming left,
so it never turns upside down. **Everything that matters for play is derived
from those three points**: the muzzle is pinned to the aim axis (bore
alignment), so the aim line, the laser beam and the lightning trail start
exactly at the visible barrel, and damage and range are untouched. The held
sprite is chosen in **the same place as the bullet's shape**. Heat is a red
overlay on the rifle; the scythe swings through its arc on each sweep and
carries a pale edge so the obsidian blade survives dark maps. **Lightning has
no sprite on purpose**: it falls from the sky, nothing has to be held, so a
small pale blue-white glow sits at the hand and flares on each strike.
Screenshots on normal and on dark Etna ground decided the per-weapon scale.
**The echo carries its own gun** (same sprite, tinted): shape says "with what",
colour says "who".

## Narcissus, and why he faces the barrel

The first sprite was a generic hero. At 68 px, beauty reads from the
silhouette: long blond hair, slim, upright, ivory and gold against the dark
crowd. The mirror-shield and chest flower vanish at this scale; effects replace
them (the XP gem, the flower where he falls). He faces where he aims: with
auto-aim, where he looks is the only real indicator of what the gun is doing,
and backing away while facing the enemy is exactly what is happening. The echo
takes its facing from **movement**, because in the recording, aim direction only
exists on firing frames.

## The echo's look: a reflection on water

A separate character would read as *a helper*, not as *your own last ten
seconds*. So the echo is **the same silhouette with a different treatment**: a
shader turns Narcissus's sprite into a reflection on water, recognisably the
same body and clearly not the live one.

| What it does | Why |
|---|---|
| Inner detail melts | Left in, it read as "a green copy" |
| Edge glows | A reflection reads by its border |
| Body translucent, edge opaque | Stacked echoes must not cover the screen |
| Horizontal ripple | What a reflection on water does |
| A brightness floor | Without it the black outline vanished on dark ground |

The edge comes from **the sprite's own black outline**, not from neighbouring
transparency (the ripple shifts texture coordinates and made those edges
flicker). Colour and transparency are driven by the echo's own fade, so the
fading logic stays in one place.

## Items

| Visual | Why |
|---|---|
| **XP gem** | A cyan **mirror shard**: reflection = repetition. The aim line's colour; valuable gems go gold |
| **Bullet** | A gold shot with a hot core and a trail |
| **Narcissus flower** | A narcissus blooms where he falls. The red burst says "you died", the flower says *who* |
| **Urns** | Drops: HP > XP > temporary power > whispers. About 2.5 a minute, half of them HP: below one Ambrosia level, and reaching one is a position decision. None while a boss lives |

## Ground: the tiles are picked by rule

32 px tiles, two terrains (stone and earth), matched at the corners. **Earth
dominates** (stone ~16%) for a mechanical reason: Antaeus draws power from
earth, and mostly-stone ground would read like the rule itself.

The engine's built-in terrain fill was not used: on noise blobs it left 50+
corner mismatches in a 48 × 48 area. Instead, tiles are picked by marching
squares: noise is sampled at cell **corners**, neighbours read the same value,
so mismatches become impossible and chunk order stops mattering. Ground is laid
in 16 × 16 chunks around the player; Antaeus's cracked ground is drawn as a
hazard on top, not tiled.

The map 1 ground was rebuilt because the old one had been darkened without
measuring the cost: the map's identity lived in the edge colour, the two
terrains barely separated, and readability had been judged against the wrong
enemy (the darkest body is Cerberus, luma 33.1). New ground: earth luma 22.7 /
saturation 0.58, stone 45.0; Cerberus's margin went from 5.5 to 10.4.

## Decor: a motion reference, not ornament

On an endless single-texture plane, you could only tell you were moving from
enemies sliding past. Decor scatters rocks, gravel, bushes, broken columns,
skulls and bones, with a set per map.

- **Size hierarchy:** rocks and columns (~40 px) are *landmarks*; gravel,
  bushes and bones (~16–21 px) are *texture*. All big reads as obstacles; all
  small vanishes.
- **Scale from enemies**, not from the canvas (a Minotaur is 53 × 73 on screen):
  ornament cannot be boss-sized.
- **Luma ~40–64, low saturation**: *ground furniture*, never a creature. The
  first correction went too dark and decor vanished: "quiet" against "gone" had
  to be measured.
- **Rarity is content:** bones and skulls are 1 in 30. Antaeus roofed a temple
  to Poseidon with his victims' skulls, so map 1 is his killing ground, but the
  skulls only work as a **sign** because they are rare.

| Decision | Why |
|---|---|
| Drawn directly, not as separate objects | Chunks are never freed; per-chunk objects would grow without limit |
| Drawn under hazards | Mechanics sit above ornament |
| No collision | ~70 enemies walk straight; rocks would need pathfinding or would snag them |
| Deterministic placement | Rocks must not move when you return |
| No roots | Roots are Antaeus's signal; as ornament they would dilute it |

The first version of the density test computed the block count wrong and made
a working placement hash look broken. **If a measurement is wrong, every
decision built on it is wrong**: verify the instrument first.

## Light

Each map has a global colour tone and one torch light on the player; no normal
maps or shadows. Light is for atmosphere and readability. Dry Earth is the
**brightest** (0.70, warm; the tutorial runs here), Serpent Bed the
**darkest** (0.52, green, so the turquoise echo trail is the brightest thing on
screen), Etna **cold blue** (0.48) with a cold white torch, because warm is
lava's language there. Screenshots overturned two choices (a 0.82 tone that
changed nothing visible, an orange torch lost next to lava), and "lights are
cheap on mobile" was measured and found wrong. See
[Light](../journal/2026-09-16-lighting.md). Pixel sharpness comes from
nearest-neighbour texture filtering everywhere.
