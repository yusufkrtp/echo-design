# 0004: A run is not split; maps are sections of one run

*Numbers and names as of version 1.3.*

The game has 3 maps, but a map is not a "level". When a boss dies, time,
level, upgrades and echoes carry on unchanged; the only thing reset is the
arena. The transition is not a separate code path, just a second pass
through the same map-entry routine the run starts with.

## Consequences

- One code path means no transition-specific class of bugs.
- The arena is built where the player stands, not at the world origin: there
  is no teleport feeling on transition ("this is a different place now").
- The boss clock counts per map, not from the run total.
- After the last map, transitions stop and the game continues as an endless
  mode; a boss is a stage, not the end of the game.
- All map definitions sit in one table; no numbers are scattered through
  the code.
