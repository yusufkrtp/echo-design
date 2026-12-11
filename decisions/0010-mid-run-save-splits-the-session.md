# 0010: Mid-run save splits the session, not the run

*Numbers and names as of version 1.3.*

An unfinished run can be written to disk and continued from the same point
from the menu (**CONTINUE**). The save is taken with **SAVE AND QUIT** in
the settings panel.

[0004](0004-one-run-maps-are-its-sections.md) (*"a run is not split; maps
are sections of one run"*) still holds. What must not be split there is the
**run itself**: when the map changes, time, level, upgrades and echoes do
not reset. What is split here is the **session**: when the player puts the
phone down and comes back, the same run continues with the same clock and
the same level. The save is not a *checkpoint*; it does not even know about
death, it is deleted on death.

## Rationale

Runs passed 10 minutes. The 18 September 2026 phone run lasted 11:04 and
finished all content (Typhon included). In a mobile game, sitting for 10
uninterrupted minutes is not always possible; until now the only answer was
losing the run.

## The save is a log, not a snapshot

Scene state (enemies, bullets, ground hazards, echoes, a living boss) is
**not written**. The only thing written is what the player has earned:
which upgrades were taken in which **order**, level, health, clock, map,
counters, boss rewards and companion.

The world is rebuilt from scratch on return, through the same map-entry
routine 0004 already uses. One code path means no save-specific class of
bugs. Serializing the scene would require a **second** code path to be
updated for every new enemy type and every new boss phase; this project has
hit the "two places drift apart and it silently goes wrong" trap many
times.

**Order is saved, not just counts.** The pool has cards that multiply a
stat and cards that add to the same stat; multiplication and addition do
not commute. If only "how many of each" were saved, a returning player
would come back with different stats than they saved, silently.

## Echoes are not saved, and that is a cost

An echo is the recording of the last 10 seconds played. Writing it to disk
and loading it would mean replaying movement made in one arena inside a new
arena. A returning player fills the recording again from scratch.

This loss is not compensated, on purpose: if "save and quit" were free it
would be an escape button pressed in the middle of a crowd. Losing the
standing echoes makes that button a **decision**.

## Limits

- **No saving during a boss fight.** Two reasons, each enough on its own:
  if the state of a half-finished boss (phase thresholds, Hydra's heads, an
  open armor window) were part of the save, every new boss mechanic would
  have to be updated here too; and leaving and returning mid-fight would
  restart the fight.
- **No saving while a decision is pending** (upgrade screen, gate choice,
  riddle). If saved, the decision would either be lost or need reopening
  in a second code path.
- The button is **not hidden** in these cases; it states the reason. Hidden,
  the player would look for it; a fixed text would lie. Only one place in
  the game builds that sentence.

## Single use

The save is deleted **as soon as it is loaded**, and death deletes it too.
If the file stayed, a player could quit before dying and reload the save to
undo death, and all of the run's risk would evaporate. For the same reason
two runs cannot be saved at once: starting a new run from the menu deletes
the old one, and that deletion needs a two-tap confirmation (the same
pattern as buying in the weapon shop).

## It does not earn currency

Earnings are only written on the death path
([0009](0009-options-are-bought-with-currency.md)). Saving and quitting
does not end the run, so nothing is earned yet; everything is written at
once when the player returns and dies.

## Consequences

- The save has its own format, version 1. On a version mismatch the save
  is treated as **missing**, with no recovery path: a mid-run save is
  temporary and lives at most one session. That is the difference from the
  run log, where a loss is permanent.
- With a save present the menu is **rearranged, not enlarged**: the column
  had 6 px of room for the footer, so there is no space for a seventh
  permanent button. The subtitle hides, START moves to a secondary row and
  CONTINUE comes first.
- The settings panel is shared by the HUD and the menu, so the button does
  not ask "who opened the panel"; it asks the running scene "can you save".
  The menu and the smoke check have no such scene, so the answer comes out
  right on its own.
