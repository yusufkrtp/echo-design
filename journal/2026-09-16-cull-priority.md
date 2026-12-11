# Cull priority: "seen", not "farthest"

*Journal entry, 16 September 2026. Numbers and names as of that date, not version 1.3.*

A filed issue asked for a change to which enemies get culled. When the enemy
cap (110) is full, the game removes enemies to make room. The old
rule was simple: **the farthest one goes.** Measurement showed it targeted the
types with special mechanics: **58% of spawns** were removed before the player
ever saw them.

### Where the rule lied

The cause is the enemy's own speed:

| Type | Speed | Removed unseen (old rule) |
|---|---|---|
| Drakaina | 62 px/s | 84% |
| Gorgon | 60 px/s | 76% |
| Chimera | 84 px/s | 75% |
| Cerberus | 118 px/s | 74% |
| Harpy | 168 px/s | 37% |
| Goblin | 105 px/s | 36% |

They all spawn on the same ring, but **the slow ones reach the screen last**, so
the answer to "farthest" was always one of them. The rule said distance and in
practice removed the slow, and types with special mechanics are slow by design.

### Four candidates measured; the issue's proposal failed

A roster simulation gained a cull-mode switch, and all four candidates were
measured **on the same 6-minute run**:

| Candidate | Removed unseen | Side effect |
|---|---|---|
| Current (farthest) | 58% | — |
| Remove ordinary types first | **61%** | **Worse** |
| 4 s protection for new spawns | 11% | Drakaina's screen time 3.3 → **0.3 s** |
| **Seen ones go first** | **0%** | Drakaina 3.3 → **3.7 s** |

The issue's own proposal (*"shift cull priority to ordinary types"*) **made
things worse**: ordinary types are fast and have already been on screen, so
removing them first fills the list with slow ones, which the next wave removes
again.

The protection candidate **guessed by time**, and the guess failed for the
slowest type: at 62 px/s Drakaina cannot reach the screen in 4 s and was removed
as soon as its protection ended.

The winner **asks the question directly**: has the player seen this one? If so,
it has shown its mechanic, and removing it is no loss. If not, removing it is
exactly the complaint. Within each group the rule is still "farthest goes
first"; among seen enemies that means "the one that left the screen", which is
the right candidate anyway.

The "has been seen" flag is **one-way**: once set, it does not reset when the
enemy leaves the screen. It answers "has it ever been on screen", not "is it on
screen now".

### Verification

- The smoke check has nine checks: the ordering rule **and** that the flag
  actually gets set.
- **A real gap in the test was found and closed:** the first version checked the
  rule on its own fake list, so with the flag fully disabled the test **still
  passed**. It now builds a real enemy and runs one frame.
