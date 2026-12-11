# Nemean Lion's sprite: making a four-legged boss

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

The Lion used the Sphinx's sprite as a placeholder. Once the fight was confirmed
on a phone it got its own, but the roster's usual approach did not work
directly, because the Lion is **not humanoid**.

**The first four-legged version failed on two counts:**

- **Eight directions were really two.** The first four were the same
  right-facing profile, the other four its mirror. The Lion never faced you or
  turned its back; in a top-down game that makes the sprite unusable.
- **It was darker than the ground.** Luma mean **30.3** / p90 **50.9** vs the
  ground's 36.5 / 47.9. The boss sank into the ground (Antaeus 60.9 / 101.7,
  Minotaur 54.4 / 69.0).

**The fix was the Cerberus approach:** make a single south-facing pose first,
then build the other directions from it, using that pose as the reference for
the body. The pose faces the camera because every direction is anchored on the
south view.

**The candidate was picked by luma, not by eye.** Means: 85.6 / 68.7 / 82.7 /
**68.9**. The chosen one (68.9, p90 134.9) sits inside the roster, between
Antaeus (60.9) and Gorgon (79). Two others stood out too much from the ground;
one had a 56.7% share of warm hues, drifting into Narcissus's gold palette.

**Canvas alignment:** clip frames (204-220 px) differed from the 172 px poses and
between directions. Each direction's frames were shifted by one shared amount so
their **average** foot line and centre match the pose (the in-loop bounce is
kept), then the canvas was grown symmetrically to **178**, keeping sprite scale
and offset valid. Drift is **under 0.5 px**.

**One 16-colour palette** for all 72 images (the Antaeus lesson): a palette per
direction shifts the boss's colour as it turns.

**Scale matched by AREA, not height**, the Harpy lesson, and mandatory here: the
placeholder was a **tall** Sphinx (162×166), the Lion a **wide** quadruped (south
113×154, east 143×128). Matching height would have pushed it off screen.

| | Placeholder (Sphinx) | Nemean Lion |
|---|---|---|
| Sprite scale | 0.512 | **0.580** |
| Sprite offset | −51.9 | **−42.6** |
| Screen area | 13038 px² | **13038 px²** |
| Foot point | 30.8 px | **30.8 px** |
| `sprite scale × body scale` | 1.024 | **1.159** (roster band 0.80-1.38) |

**Bob disabled:** on top of a real walk cycle it adds a fake hop. Antaeus,
Minotaur and Chimera have no bob either.

Walk and pounce clips: 8 directions × 4 frames, with the mane kept in every
frame.

> **Rule: for a four-legged creature, start from one south-facing pose and build
> every other direction from it.** A mirrored side profile cannot give a top-down
> game its front and back views.
