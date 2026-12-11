# The barrel should not fire before it turns

*Journal entry, 8 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest note: *"When switching to a new enemy, a bullet goes to where the old
target was."*

The two halves of aiming ran at different speeds. Target selection switches
**instantly** (when the old target dies or someone clearly closer appears), while
the barrel turns towards the new target **smoothly** at 14 rad/s. The firing
step checked neither; it only asked "is there a target".

The gap is measurable: the barrel turns **13.4°** per frame. For a target 90°
away, alignment takes **7 frames (0.11 s)**: one bullet at the starting fire
rate (4.5/s), two in a near-cap build (13.4/s). Those bullets go **into the
gap**, towards neither target. That is why it shows early with a single pistol:
a lone stray bullet is countable; inside a wall of bullets it is invisible.

**Turn speed was not raised.** An instantly turning barrel is exactly what kills
the positioning choice. The turn stays, and **firing waits for it**: no bullet
leaves until the barrel is within 6° of the target.

- **The threshold comes from the smallest enemy's angular size, not the
  boss's:** Goblin radius 20 px at a typical ~300 px range →
  `atan(20/300)` = 3.8°. Any smaller deviation lands on the target anyway, so
  waiting longer buys nothing.
- **The cooldown is not touched** and keeps counting below zero, so the bullet
  leaves on the frame the barrel aligns. Resetting it would add a full trigger
  interval per target switch, a real fire-rate loss.
- **Manual aim is exempt:** there a wasted bullet is the player's choice, and
  waiting would make the override feel late and unresponsive.

The smoke check confirms the barrel does not fire while facing away, fires
**immediately** once aligned, and does not wait under manual aim.
