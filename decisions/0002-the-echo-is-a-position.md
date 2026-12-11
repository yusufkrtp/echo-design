# 0002: The echo does not move with you; it is a position

*Numbers and names as of version 1.3.*

The echo first moved along with the player (it was anchored to the player);
the reason was "the map is an empty plane, absolute coordinates mean
nothing". Once the closed arena arrived that reason fell away: every point
is now a place. **The anchor is now off**: the echo replays its recording at
the real coordinates where you left it.

## Consequences

- Refreshing was added (refresh range 150 px, refresh rate 2.0): while the
  player is in range, the echo's age winds back. Fading was not removed;
  without it echoes would pile up and play the game for the player. A
  position is not permanent, it needs upkeep.
- Arena clamping was needed in two places: at birth and during playback.
- When the cap is full, removing the oldest echo by birth order became
  wrong; since refreshing separates age from birth order, the freshest
  position was the first to be removed.
- The anchor stays a setting: switched back on, the old behavior works.
