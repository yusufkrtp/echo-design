# Minute 5-6 performance fix

*Journal entry, 9 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest note: *"the game starts to stutter later on, around minute 5-6. I
think it's both the huge number of projectiles and textures like Empusa's
flames."*

The first half of that guess **turned out wrong**: bullets are not the culprit.
A performance run plays the real game for 400 s (fixed 60 fps, vsync off, the
mobile renderer) and every 30 s logs frame cost, worst frame,
enemies / bullets / hazards / nodes / draw calls, physics load and **hitches**
over 25 ms.

### Root cause: a hazard cap that did not work

The game already had a hazard cap of 28, but it did not hold during same-frame
bursts. Removal is deferred to the end of the frame:

1. The scene has 27 hazards.
2. In the same frame, 50 Empusas spawn embers.
3. Every request sees the same old count (27) and thinks it is under 28.
4. All fifty hazards get added; the cap is 28 on paper but the scene reaches 77.

The profile caught this directly: **99 hazards** in the scene, 1096 draw calls
and a 13.75 ms average frame. In the same windows the bullet count stayed between
14 and 40 and did not correlate with frame time.

Fix: the hazard being replaced stops counting **immediately**, before its
deferred removal. The next request sees the new count, and the total stays at
28. The node is still freed safely at the end of the frame, never in the middle
of a physics step.

Second fix: cracked ground redrew itself every frame even while its drawing was
static. One crater draws 13 primitives (3 circles, 2 arcs, 8 cracks) and none of
the pattern changes over time. It no longer redraws in the static phase; only
during the last 20% fade does it refresh, at 4 Hz. Warning and burn animations
were left alone.

### Before / after on the same 6:40 run

- **Hazard peak:** 99 → **28** (cap 28, holding)
- **Frame cost at 5:30:** 8.46 → **4.41 ms** (**48% lower**)
- **Frame cost at 6:00:** 9.32 → **5.14 ms** (**45% lower**)
- **Hitches above 25 ms after 5:00:** 1 → **0**
- At 6:40, with 57 enemies + 87 bullets + 28 hazards, frame cost is 5.21 ms.

The five shader/instantiation spikes early in the run (1:20-2:34, 45-84 ms) are a
separate issue; there are **no spikes at all after 3:00.** A phone's real GPU and
thermal cost differ from a desktop's, so the result still needs confirming on
the device, but the reported minute 5-6 buildup is closed on the game's side.
