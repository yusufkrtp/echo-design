# First minute, second pass: the problem was distance, not count

*Journal entry, 5 September 2026. Numbers and names as of that date, not version 1.3.*

Even after the spawn count was doubled, the feedback stayed the same.
Playtest note: *"it would help if enemies spawned closer."* More spawns only
**lengthened an invisible queue**.

The old system spawned on a 1050 px circle around the player, with two flaws.

**(1) The screen is a rectangle.** Measured with a spawn-reach simulation:

| Type | Spawned at the side | Spawned above |
|---|---|---|
| Goblin (105 px/s) | 197 px → 1.9 s | **570 px → 5.4 s** |
| Harpy (168 px/s) | 197 px → 1.2 s | 570 px → 3.4 s |
| Eidolon (132 px/s) | 197 px → 1.5 s | 570 px → 4.3 s |

A Goblin spawned above walked **5.4 s** before entering the screen: the player
saw "no enemies", then suddenly many.

**(2) On phones it failed the other way.** With the stretch aspect set to
"expand", a 20:9 screen shows a 2133×960 world. Half its width is 1067 px, more
than 1050, so side spawns appeared **on screen**. One constant was both too far
and too close.

New system: spawn a fixed margin **outside the edge of the visible area**, on
the **perimeter of the rectangle**. (A random angle on an ellipse clusters on
the narrow axis, so most enemies would come from above.)

| | 0 s | 60 s | 240 s |
|---|---|---|---|
| Margin | 90 px | 135 px | 260 px *(cap)* |
| Goblin's off-screen time | **0.9 s** | 1.3 s | 2.5 s |

The margin grows so early enemies arrive fast and the late crowd does not burst
on top of the player. The visible area is **read** from the viewport rather than
assumed, because with "expand" it depends on the device.
