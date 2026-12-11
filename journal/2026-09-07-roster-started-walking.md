# The roster started walking

*Journal entry, 7 September 2026. Numbers and names as of that date, not version 1.3.*

Seven enemy types, Antaeus, three companions and Narcissus's four missing
diagonals got walk animations.

**Eidolon deliberately does not walk**: it glides, its feet were already
removed, and a walk would break its character. (Harpy was on this list too,
until [Harpy took flight](2026-09-07-harpy-took-flight.md).) Its motion still
comes from the generic bob. "Would a real walk clash with the fake bob" was
solved by **not giving Eidolon a walk clip**, not by an exception: a type
without a walk clip keeps its single pose.

**Attack clips only for types that really attack.** Gorgon's attack is a passive
slowing aura and Ker's is its own death; neither has a **moment**, so neither
has a telegraph. The remaining three:

| Type | When the clip plays |
|---|---|
| **Minotaur** | Windup + dash (not recovery: that is the player's hit window, and the enemy must look still) |
| **Chimera** | Windup + breath |
| **Antaeus** | The 1.1 s freeze after the marker |

The attack clip **takes priority over walking** (keying off speed would drop
back to walking mid-dash), and it **plays once and holds the last frame**: a
looping punch reads as "keeps hitting" and blurs where the telegraph ends.

### What a clip must keep

The walk cycles held up on most types (Gorgon's snake hair, Chimera's mane,
Empusa's flame and Cerberus's heads survived), but three clips broke the same
way: **the body was redrawn, the attachments were not.** Antaeus's walk lost the
shoulder grass; Minotaur's punch turned into a blob (and grew blue shorts);
Chimera's attack became a lunging lion, though Chimera *stands still* while
breathing. All three were redone with the missing element specified.

**Rule: a clip must keep everything beyond the body (grass, horns, mane), and a
pose tied to a mechanic must match that mechanic.**

### Canvas mismatch

Some animation clips came on a **different canvas size** from the poses
(Antaeus 180 → 244, Minotaur 180 → 192, Chimera 180 → 188). The engine centres
the texture, so the enemy **jumps the moment it starts walking or attacking**,
easy to dismiss as "a bit of stutter". Fix per clip: shift each direction's
**average** foot line and horizontal centre to the pose's (the in-loop bounce
survives), then grow the canvas symmetrically so sprite scale and offset stay
valid (Minotaur 184, Chimera 194, Antaeus 194; screen sizes unchanged). The
smoke check now checks canvas mismatch, partial rosters, per-direction frame
counts, four distinct loop frames, and attacks overriding walks.

**Antaeus uses one palette.** All 72 images map to a single palette from one
pool. This also fixed an earlier bug where the eight pose directions had
separate palettes (101 colours) and the boss shifted colour as it turned.
