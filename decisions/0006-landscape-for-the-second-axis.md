# 0006: Landscape screen: for the second axis, not a wider view

*Numbers and names as of version 1.3.*

On a portrait phone, working two thumbs at once left no hand to hold the
phone; that is why the aim joystick was removed and aiming was automated.
The player's decision moved from "where do I shoot" to **"where do I
stand"**, and that was the decision the game wanted. In landscape the palms
hold the phone, so a second axis costs nothing: **this is the real reason
for landscape**, the wider view is secondary.

## Consequences

- Aim override (manual aim) is not a persistent mode, it is on while held:
  a persistent mode would add another question, "which mode am I in".
- Barrel turn speed is capped at 14 rad/s; if you could turn around
  instantly, facing would stop being a position decision and jumpy shot
  directions would be written into the recording.
- Aim has a range too (the aim range, see
  [0001](0001-echo-aims-with-a-cone-tolerance.md)): a weapon with range but
  aim without it read as a bug.
