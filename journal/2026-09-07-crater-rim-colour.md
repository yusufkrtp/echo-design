# Crater rim colour: from clay to ash

*Journal entry, 7 September 2026. Numbers and names as of that date, not version 1.3.*

The cracked rim had been about `(155,126,86)`, an earth/clay tone, and that was
right at the time. The same day Antaeus's **real sprite** arrived and the boss
turned clay-coloured too: the old rim colour was **48 units** from Antaeus's
lightest tone `(176,144,128)`, so the rim vanished against his body the moment
he covered the crater.

This is not cosmetic. Antaeus's only mechanic is healing on intact ground
(ground regeneration, 40/s), so what the player must read is exactly "is the
boss on cracked ground right now", and that question is asked while the boss
stands on it.

The new colour is `(199,196,189)`, ash grey. It separates by **chroma**, not
**hue**: Antaeus's palette is saturated (chroma 0.33, R > G > B), the ash is
0.04, so it cannot resemble the boss's palette whatever the hue, and it holds up
under colour blindness. Luma 0.77, far from the ground (0.14) and the boss
(0.40).

The rim colour is defined **once**, and the smoke check reads that definition
and compares it with the boss's tint. The first version of the check copied the
value into the test and measured nothing; a test that checks its own copy is no
test.
