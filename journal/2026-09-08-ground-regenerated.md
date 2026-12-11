# Why the ground was remade

*Journal entry, 8 September 2026. Numbers and names as of that date, not version 1.3.*

The old tileset had been **darkened** so Minotaur (luma 70) would not sink into
it. That worked, but its cost was never measured:

| | Luma | Hue | Sat |
|---|---|---|---|
| Old earth (dominant, ~84%) | 27.6 | 3° | 0.18 |
| Old stone (~16%) | 43.7 | 254° | 0.22 |

Three problems:

1. **The map's identity was not on screen.** Dry Earth's edge colour is reddish
   brown, but the ground was blue-grey at saturation 0.18; an edge line carried
   the identity, not the ground.
2. **Weak terrain separation:** 16 luma in the same cold colour family did not
   make the stone patches show.
3. **The readability check looked at the wrong type.** An earlier version of
   this note called Eidolon the darkest silhouette; measured body medians
   (outline excluded) put Eidolon at **81.5**, fourth brightest. The real risk is
   **Cerberus: 33.1**, only **5.5 luma** from the dominant ground.

**New values:**

| | Luma | Hue | Sat |
|---|---|---|---|
| Earth | **22.7** | 21° | **0.58** |
| Stone | **45.0** | 117° | 0.27 |

Cerberus's margin 5.5 → **10.4**; hue gap to stone 47° → **179°** (the old stone
at 254° was Cerberus's (301°) nearest neighbour). Terrain separation 16 →
**22 luma + 96° hue**. Minotaur (69) and Antaeus (71) sit well above both.

**Lesson: identity comes from hue, quiet from luma.** The old ground loaded both
jobs onto luma, so darkening it lost identity and separation together. The new
ground is *darker* (22.7 < 27.6) but *more readable*, because separation moved
into colour.

**Design choices:**

- **No outlines.** A black outline says *this is alive*; outlined ground would
  take away Cerberus's (luma 33) last separation channel.
- **Round shapes.** The open question "do the 32 px stone edges look like stairs"
  was answered yes for the old atlas; round edges made them organic.
- **No transition height.** Stone is scatter, not outcrops; a height step would
  stop cracked ground from sitting on top.
- **Stone is not masonry.** A first attempt gave jointed paving: ruin flooring in
  Antaeus's barren arena, and high-frequency lines that would be noise under 70
  enemies. Only the stone was redone.

Colour correction is **saturation first, then scaling in luma space** (scaling
HSV value, which is not luma, flattened both terrains to one brightness), and
quantisation is **per class** (12 + 12 colours; a shared palette cut separation
from 17 to 9.5).

**The atlas keeps the old layout, so the terrain logic did not change:** 20
tiles (4×5), 14 mixed corners plus **3 plain earth and 3 plain stone variants**
that break texture repetition. The variants are the plain tile rotated 90° or
180°, which cannot break corner matching; the crack motif stays inside the tile.
(The smoke check's seam counter only counts corner terrain mismatches, not pixel
continuity.)

**Still open:** not yet seen on the phone. The question is the **cracked-ground
palette**: Antaeus is clay, the new earth is warm red; does cracked ground stand
apart from both?
