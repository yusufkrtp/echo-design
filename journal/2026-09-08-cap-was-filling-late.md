# The enemy cap was actually filling up late in the run

*Journal entry, 8 September 2026. Numbers and names as of that date, not version 1.3.*

6 Sept feedback: the enemy quota could grow more so the game gets harder over
time. The first instinct was "70 is low", but **the real flaw was not that 70 was
low**: the cap was already **full** at `(70 − 24) / 0.26 = 177` s, so after
minute 3 the game stopped intensifying and the rest of the run sat at a flat cap.
The roster surge (first at 235 s) arrives exactly there, but with the cap no
longer growing, the base under the surge stayed flat too: the late game's only
source of intensity was riding on a flat floor.

The starting cap (24) and its growth (0.26 per second) were **not touched**: the
first minute's pacing had been measured and settled on 5 Sept, and blaming it
would be a misdiagnosis. The cap maximum went 70 → **110**: the cap now fills at
~331 s, so the game keeps intensifying until 5.5 minutes (the cap at 240 s rises
from 70 to 86 along the way).

**The measuring tool had its own bug.** The pacing simulation kept its own
hand-copied value of the cap maximum (70), so it kept reporting the old value
after the game changed. The two were synced. A tool keeping its own copy of a
source value is a bug class of its own (the same one as the first
[crater rim colour](2026-09-07-crater-rim-colour.md) test).
