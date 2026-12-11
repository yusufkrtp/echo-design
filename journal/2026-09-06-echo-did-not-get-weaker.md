# The echo did not get weaker, the weapon grew

*Journal entry, 6 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest note: *"The echo mechanic still feels weak."*

The 5 Sept echo pass had raised the echo's hit rate from 17% to 53%: the aim was
fixed, the feel was not. The cause is not in the echo. An echo takes a
**snapshot** of the weapon at birth, and while the player grows fast, that
snapshot goes stale every second. Before the time gate the player grew 3.5× in
the first 40 seconds, so an echo born 12 seconds earlier carried half of what
the player carried.

After the [time gate](2026-09-06-time-gate.md), measured with an echo-lag sweep:

| s | Current DPS | DPS 12 s earlier | Echo's share |
|---|---|---|---|
| 30 | 218 | 188 | 54% |
| 90 | 849 | 628 | 50% |
| 240 | 4821 | 4821 | 57% |

**The cone was not touched.** The design threshold was "if the echo's share on
the death screen is below 25%, widen the cone to 60-70°"; the measurement says
50%. A cone sweep also showed that going from 50° to 65° only moves the share
from 29% to 30%: the cone was not the echo's problem. Had the order been wrong,
the echo would have been inflated for nothing.
