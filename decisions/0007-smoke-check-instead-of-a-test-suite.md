# 0007: No automated test suite; a smoke check instead

*Numbers and names as of version 1.3.*

The project has no unit or integration tests, by choice. The bar for
verification is "the game starts and prints no errors": the game is
launched with sound muted at engine level and closed after 2 seconds, an
in-project smoke check runs its checks, and music and fonts have their own
check scripts.

## Rationale

In a small, solo-designed game focused on feel and balance, most of the
value is in measurement tools. These are not tests but simulations that
produce numbers for design decisions. Instead of regression tests, the
project builds measurement tools. The largest of them is the
[test bot](../testing/test-bot.md), which plays whole runs.

## Consequences

Things that break silently need their own script: when the font path
breaks, Godot prints no warning, falls back to the default, and Turkish
letters turn into tofu (□). That is why fonts are verified with a script,
not by eye.
