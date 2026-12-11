# Upgrade tree screen

*Journal entry, 6 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest note: *"we could add a screen in the main menu to see the level-up
options, so a player who picks a path understands which path they lose."*

The card line `⚿ pick this and you'll never see the other two weapons again`
says *what you will lose*, but you first need to know **what it is**. A player
who never saw Volley has not lost it; they just never learn it exists.

The menu gained an **UPGRADES** button. The screen **reads** the upgrade pool
instead of copying it (families from each card's requirements, lock groups from
its locks, text from its description), so no second list can drift out of sync.
Order: **CLOSED WHEN PICKED** first (the screen's reason to exist), then the base
pool, then the families. Time-gated upgrades get a `⏱` line saying when they
open, or the gate would read as "broken". It is a reference for before and after
a run, not something to read at decision time.

**It was invisible on the phone: the parent had no size.** Opening the screen
built 150 rows and nothing showed. The menu's root control had a size of (0,0),
so the tree's anchors resolved to nothing. Desktop sizes the root correctly, so
only Android broke. The device log also showed UPGRADES could be tapped twice
(an open screen that blocks input should swallow that). Fix: the screen takes
its size from the viewport when it opens, instead of from its parent.

> Lesson: desktop testing **cannot** see this class of bug. The device log was
> the only sure way, and it was reached only after three rounds of guessing; for
> the next mobile-only bug, read the device log first. The smoke check now
> confirms the screen covers the viewport and lists **all 57 upgrades**. The
> second check caught uppercasing turning the Turkish card name
> `İkinci Tabanca (Second Pistol)` into `IKINCI TABANCA`; uppercasing was removed.

*Later: the menu's Upgrades page was replaced by an Updates page.*
