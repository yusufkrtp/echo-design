# The card's fourth channel: shape

*Journal entry, 7 September 2026. Numbers and names as of that date, not version 1.3.*

The rarity table was written before phone play, and all four of its channels
stayed **inside** the card. The eye turns from the crowd and reads the outline
first, and the three rarities still had the same silhouette.

Shape now comes from two places:

- **Corner radius** differs for all three, in a deliberately non-monotonic order
  (10 → 4 → 20). The goal is three unmistakable silhouettes, not a scale.
- **An outer halo** only on Legendary: a thin gold line 3 px off the card,
  pulsing **out of phase** with the frame (in phase they would read as one thick
  line).

This is the first thing that separates gold's two meanings (`NEW PATH` /
`LEGENDARY`): they share a **colour**, not a **shape**.

The visual plan had budgeted an illustrated card frame here. The free version
came first, following the plan's own rule (*no illustration before measuring*);
a single frame texture would also be stretched over three card heights. It will
be checked on the phone, and an illustrated frame remains an option.

The halo is a UI element, not a drawing, and it **must ignore touch input**:
decoration that eats taps shows up on phones as "the card can't be pressed". The
smoke check tests it.
