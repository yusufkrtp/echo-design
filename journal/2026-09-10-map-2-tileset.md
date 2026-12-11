# Map 2 ground: the Serpent Bed tileset

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

**A ground tint alone was not enough.** With a green tint the ground was still
map 1's brown, just darker: a tint **multiplies**, so it cannot turn brown into
green, and one multiplier cannot push two materials apart. In the swamp, earth
has to go **green** and stone **blue**.

**The set was not remade; its palette was swapped.** The 20 tiles of map 1's
set are tied pixel by pixel to the terrain's marching-squares table; a new atlas
would mean rebuilding that table, and one shifted tile flips the whole map (it
once came out 78% stone). Geometry is kept; only colour moves.

The mapping **keeps deviation** (`c' = target + (c − source)` within each colour
group), so shading and pixel noise survive; a flat assignment would make the
tiles look plastic.

| Group | Source | Target | Became |
|---|---|---|---|
| Earth | (36,21,15) | (31,42,25) | Mossy mud |
| Stone | (47,54,39) | (30,56,66) | Still water |
| Grey | (28,28,28) | (24,34,40) | Stone under water |
| Blue | (20,50,65) | (30,74,88) | Water reflection (the only animated group) |

The swap **fails if any colour is left unmapped** (a leftover map 1 brown pixel
would be a silent stray blot). All 22 colours are mapped.

Switching tile sets must **re-read** the set's source id: the id belongs to the
set, and a stale one leaves an empty map without any error.

The ground tint stays but is very light (0.86, 0.96, 0.88); it only seats the
decor on the new ground. A side-by-side screenshot shows both maps: map 1 brown
with khaki patches, map 2 green with blue water patches. Not seen on a device
yet.
