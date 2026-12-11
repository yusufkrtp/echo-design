# Controls and feel

*Numbers and names as of version 1.3.*

## Controls

**Landscape, two thumbs.** Bottom left: floating movement joystick. Bottom
right: **aim override** — while your thumb is down the barrel turns where you
say; lift it and auto-aim continues. The game is fully playable without the
right thumb: the second axis is an **exception channel**, not a control
scheme. Why landscape:
[decision 0006](../decisions/0006-landscape-for-the-second-axis.md).

| Zone | Where | Covers (anchors, not pixels) |
|---|---|---|
| Move | Bottom left | 0–42% of width, 32–100% of height |
| Fire / aim | Bottom right | 58–100% of width, 32–100% of height |
| Dead zone | Top strip + middle gap | No joystick spawns |

The old split-screen scheme let a finger reaching for the timer turn the
barrel and the palm holding the phone walk the character. The aim joystick is
**red**, movement white (white and pale blue couldn't be told apart); the red
is defined once and reused. The held weapon shows where you aim; an older red
aim line in front of it was removed (on the phone it read as a red bar). PC:
**WASD** move, **arrow keys** aim, **Space** detonates.

| Rule | Value | Why |
|---|---|---|
| Target lock | A new target must be ≥25% closer | Otherwise aim jitters between equidistant enemies |
| Barrel turn | 14 rad/s (half turn ≈ 0.22 s), also under override | Facing stays a position decision; jumpy directions would be recorded |
| Override | Only while held | A toggle adds "which mode am I in" |
| No target | Still fires | So you can clear the way you are running |
| Dead zone | 0.3 (movement 0.15) | Override must not trigger by accident |

The barrel is a **short line** in front of the player, because with auto-aim
where you face must be visible. It dims with no target; under override it
lengthens (34 → 46 px) and goes full bright, in the joystick's red.

**Aim has a range**, derived from the bullet's range (0.62 s × 950 px/s =
589 px, plus 12%) rather than typed in, because Long Barrel scales bullet
lifetime. → [Aim has a range](../journal/2026-09-05-aim-range.md)

**The barrel doesn't fire until it has turned**: firing waits until the barrel
is within 6° of the target (the smallest enemy's angular size); before that
rule, about 7 frames per target switch fired at nothing.
→ [Barrel alignment](../journal/2026-09-08-barrel-alignment.md)

## Mobile layout

The UI is laid out on a **1280×720 base**, but the stretch mode keeps the
height at 720 and widens the width (a 20:9 phone gives ~1600×720) — **fixed
pixel coordinates break here.** Three rules:

1. **Panels sit centred in a container.** A fixed 608×568 box overflowed.
2. **Modal screens must not cover the screen.** With full-width buttons the
   finger already on screen made irreversible picks. Cards sit in the middle
   with a wide dead area that swallows touches, plus a **400 ms input
   guard**.
3. **HUD at the top, bottom corners belong to the thumbs** (top 30%).

The HP bar sits top left; at the bottom it was under the thumb. It is 300 px
at 100 max health and grows with the maximum (cap 520 px, clear of the
clock), with a `current / max` number inside, a "+N" and glow when the maximum
rises, and a white damage trail that melts after 0.35 s. Below 30% health the
screen edges pulse red, and a small bar under Narcissus shows after a hit. The
XP bar stays full width — a thin strip that reads as the screen edge. Margin
26 px. Full-screen panels take their size from the viewport: on the phone,
some had opened at 0×0.

## Hit feel

"Sharp Tip +20%" is a promise, a flying number is proof.

| Effect | Where | Note |
|---|---|---|
| Screen shake | Kill 0.03×size · blast 0.35 · hit 0.45 · your death 0.8 | *Trauma* accumulates |
| Hitstop | **Only** when you take damage, 0.06 s | On every kill the game would look stuttery |
| Damage numbers | Per enemy every 0.16 s, merged | 11 pellets as 11 numbers is unreadable |
| Knockback | 210 px/s, decays fast | The hit *affects* the enemy |
| Swell + white flash | 0.09 s | The hit itself |
| Muzzle flash + recoil | 0.06 s | Firing is a *moment* |
| Death burst | 8 pieces in the enemy's colour | What died, at a glance |
| Red flash | Whole screen when you're hit | In a crowd you don't read the HP bar |
| XP bar glow | On pickup | The echo's kill behind you paid out |

Three limits: **caps** (22 damage numbers, 16 bursts; when full, new effects
are skipped — a missing effect beats a frame drop), **numbers, not objects**
(flash, recoil, swell and knockback are plain values on the enemy), **glow is
a counter, not an animation** (late game has hundreds of hits a second).

## Tutorial level

Five hint lines in the first run weren't enough: they spoke *inside a real
run*, with the crowd and the boss clock competing. A line read like that
reminds, it doesn't teach. **But it's not a separate screen** either — the
Sphinx was pulled out twice for being a screen in the middle of movement. The
game itself plays; only **the roster and the clock** belong to the tutorial:
enemies spawn when a step asks, bosses and surges are off, the echo waits for
its step.

**The line comes first.** Each step has a question that stays until the verb
is done and an answer that stays briefly after — a line disappearing is not a
confirmation.

| # | Teaches | Closes when |
|---|---|---|
| 1 | Walking | 260 px walked |
| 2 | The gun fires by itself | 3 kills |
| 3 | Taking over aim | Touching aim **or 10 s** |
| 4 | The echo is born | An echo was born |
| 5 | The echo kills for you | The echo's first kill |
| 6 | Picking a card | An upgrade chosen |
| 7 | DETONATE ECHO | A detonation |

Only step 3 has a timeout: aim override is the **only optional control**. One
enemy type (Goblin) throughout: the lesson is controls, not the roster. The
tutorial writes nothing to the run log and pays nothing (otherwise every first
record would be the tutorial, and the cheapest farm), and it marks the profile
so the first-run hint lines stay silent.
→ [Tutorial without stopping the game](../journal/2026-09-16-tutorial.md)
